"""Abstract LLMProvider interface, rate limiter, structured JSON retry, and cost estimation."""

from __future__ import annotations

import json
import re
import threading
import time
from abc import ABC, abstractmethod
from collections import deque
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from docagent.ir.models import ModuleIR, ProjectIR

T = TypeVar("T", bound=BaseModel)

_JSON_BLOCK_RE = re.compile(r"```(?:json)?\s*(\{.*\})\s*```", re.DOTALL)

# Approximate USD per 1M tokens (input, output)
MODEL_PRICING_USD_PER_1M: dict[str, tuple[float, float]] = {
    "gemini-2.5-flash": (0.15, 0.60),
    "gemini-2.0-flash": (0.10, 0.40),
    "gemini-2.5-pro": (1.25, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4o": (2.50, 10.00),
    "claude-3-5-sonnet-latest": (3.00, 15.00),
    "claude-3-5-haiku-latest": (0.80, 4.00),
    "llama3.1": (0.0, 0.0),
    "qwen2.5-coder-0.5b-lora": (0.0, 0.0),
    "custom-seq2seq-transformer": (0.0, 0.0),
    "mock-deterministic": (0.0, 0.0),
}


class LLMResponse(BaseModel):
    """Metadata and raw content returned by an LLM call."""

    content: str
    input_tokens: int = 0
    output_tokens: int = 0
    model: str
    provider: str


class CostEstimate(BaseModel):
    """Pre-execution token and cost estimate for LLM documentation generation."""

    provider: str
    model: str
    modules_count: int
    batches: int
    estimated_input_tokens: int
    estimated_output_tokens: int
    estimated_cost_usd: float


class StructuredOutputError(RuntimeError):
    """Raised when an LLM fails to return valid Pydantic-conforming JSON after retries."""


class RateLimiter:
    """Thread-safe sliding-window rate limiter (requests per minute)."""

    def __init__(self, requests_per_minute: int = 30) -> None:
        """Initialize the limiter with a maximum request count per 60-second window."""
        self._rpm = max(1, requests_per_minute)
        self._timestamps: deque[float] = deque()
        self._lock = threading.Lock()

    def acquire(self) -> None:
        """Block until a request slot is available under the configured RPM."""
        while True:
            with self._lock:
                now = time.monotonic()
                while self._timestamps and now - self._timestamps[0] >= 60.0:
                    self._timestamps.popleft()
                if len(self._timestamps) < self._rpm:
                    self._timestamps.append(now)
                    return
                sleep_for = 60.0 - (now - self._timestamps[0])
            time.sleep(max(0.01, min(sleep_for, 1.0)))


def estimate_tokens(text: str) -> int:
    """Estimate token count deterministically (~4 characters per token)."""
    return max(1, (len(text) + 3) // 4)


def extract_json_payload(raw_text: str) -> str:
    """Extract a JSON object string from raw LLM output (stripping Markdown fences if present)."""
    stripped = raw_text.strip()
    match = _JSON_BLOCK_RE.search(stripped)
    if match:
        return match.group(1).strip()
    first = stripped.find("{")
    last = stripped.rfind("}")
    if first != -1 and last != -1 and last > first:
        return stripped[first : last + 1]
    return stripped


def batch_modules_by_tokens(
    modules: list[ModuleIR],
    max_tokens_per_batch: int = 6000,
) -> list[list[ModuleIR]]:
    """Group modules into deterministic batches without exceeding `max_tokens_per_batch`."""
    batches: list[list[ModuleIR]] = []
    current_batch: list[ModuleIR] = []
    current_tokens = 0

    for mod in sorted(modules, key=lambda m: m.path):
        mod_tokens = estimate_tokens(mod.model_dump_json())
        if current_batch and (current_tokens + mod_tokens > max_tokens_per_batch):
            batches.append(current_batch)
            current_batch = [mod]
            current_tokens = mod_tokens
        else:
            current_batch.append(mod)
            current_tokens += mod_tokens

    if current_batch:
        batches.append(current_batch)
    return batches


def estimate_project_cost(
    project: ProjectIR,
    provider: str,
    model: str,
    max_tokens_per_batch: int = 6000,
    modules_to_process: list[ModuleIR] | None = None,
) -> CostEstimate:
    """Compute pre-flight token and USD cost estimate for a ProjectIR."""
    target_modules = modules_to_process if modules_to_process is not None else project.modules
    batches = batch_modules_by_tokens(target_modules, max_tokens_per_batch=max_tokens_per_batch)
    input_tokens = sum(estimate_tokens(m.model_dump_json()) + 350 for m in target_modules)
    # Architecture + README + API enrichment overhead
    if project.modules:
        input_tokens += 1200
    output_tokens = int(input_tokens * 0.45)

    in_rate, out_rate = MODEL_PRICING_USD_PER_1M.get(model, (0.20, 0.80))
    if provider in {"ollama", "finetuned", "seq2seq", "mock"}:
        in_rate, out_rate = (0.0, 0.0)
    cost = (input_tokens / 1_000_000) * in_rate + (output_tokens / 1_000_000) * out_rate

    return CostEstimate(
        provider=provider,
        model=model,
        modules_count=len(target_modules),
        batches=len(batches) + (2 if target_modules else 0),
        estimated_input_tokens=input_tokens,
        estimated_output_tokens=output_tokens,
        estimated_cost_usd=round(cost, 6),
    )


class LLMProvider(ABC):
    """Abstract base class for DocAgent LLM providers."""

    provider_name: str
    default_model: str

    def __init__(
        self,
        model: str | None = None,
        temperature: float = 0.0,
        requests_per_minute: int = 30,
        max_retries: int = 3,
        timeout_seconds: float = 60.0,
    ) -> None:
        """Initialize provider configuration and rate limiter."""
        self.model = model or self.default_model
        self.temperature = temperature
        self.max_retries = max_retries
        self.timeout_seconds = timeout_seconds
        self.rate_limiter = RateLimiter(requests_per_minute=requests_per_minute)
        self.call_count = 0
        self.total_input_tokens = 0
        self.total_output_tokens = 0

    @abstractmethod
    def _complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        """Execute a raw completion request against the backing model API."""

    def generate_text(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        """Rate-limited deterministic text completion."""
        self.rate_limiter.acquire()
        response = self._complete(system_prompt, user_prompt)
        self.call_count += 1
        self.total_input_tokens += response.input_tokens
        self.total_output_tokens += response.output_tokens
        return response

    def generate_structured(
        self,
        system_prompt: str,
        user_prompt: str,
        response_model: type[T],
    ) -> tuple[T, LLMResponse]:
        """Request JSON matching `response_model`, retrying with validation feedback on failure."""
        current_prompt = user_prompt
        last_error: Exception | None = None

        for attempt in range(1, self.max_retries + 1):
            response = self.generate_text(system_prompt, current_prompt)
            raw_json = extract_json_payload(response.content)
            try:
                parsed = json.loads(raw_json)
                validated = response_model.model_validate(parsed)
                return validated, response
            except (json.JSONDecodeError, ValidationError) as exc:
                last_error = exc
                current_prompt = (
                    f"{user_prompt}\n\n"
                    f"[RETRY {attempt}/{self.max_retries}] Your previous response was invalid JSON or "
                    f"failed schema validation: {exc}\n"
                    f"Return ONLY valid JSON conforming strictly to the schema."
                )

        raise StructuredOutputError(
            f"Provider {self.provider_name} ({self.model}) failed to produce valid "
            f"{response_model.__name__} after {self.max_retries} attempts: {last_error}"
        )
