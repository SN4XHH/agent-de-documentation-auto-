"""Pydantic v2 request and response schemas for the DocAgent FastAPI backend."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

ProviderLiteral = Literal["gemini", "openai", "anthropic", "ollama", "finetuned", "seq2seq", "mock"]


class ProjectCreate(BaseModel):
    """Payload to register a repository project."""

    name: str = Field(min_length=1, max_length=200)
    root_path: str = Field(min_length=1, max_length=1024)
    description: str = ""
    language: Literal["fr", "en"] = "fr"
    provider: ProviderLiteral = "gemini"
    model: str | None = None


class ProjectUpdate(BaseModel):
    """Payload to update project settings or LLM defaults."""

    name: str | None = None
    description: str | None = None
    language: Literal["fr", "en"] | None = None
    provider: ProviderLiteral | None = None
    model: str | None = None


class ProjectOut(BaseModel):
    """Serialized project record."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    root_path: str
    description: str
    language: str
    provider: str
    model: str | None
    created_at: datetime
    updated_at: datetime


class GenerateRequest(BaseModel):
    """Payload to trigger an asynchronous documentation generation job."""

    mode: Literal["full", "incremental"] = "full"
    provider: ProviderLiteral | None = None
    model: str | None = None
    lang: Literal["fr", "en"] | None = None


class JobOut(BaseModel):
    """Asynchronous generation job status and metrics."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    project_id: str
    mode: str
    status: str
    provider: str
    model: str | None
    progress: int
    current_step: str
    modules_processed: int
    cache_hits: int
    llm_calls: int
    tokens_used: int
    estimated_cost_usd: float
    error_message: str | None
    started_at: datetime
    finished_at: datetime | None


class DocumentSummaryOut(BaseModel):
    """Latest version metadata for a documentation file."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    project_id: str
    path: str
    doc_type: str
    version: int
    sha256: str
    created_at: datetime


class DocumentOut(DocumentSummaryOut):
    """Full document content with version history metadata."""

    content: str
    versions: list[DocumentSummaryOut] = Field(default_factory=list)


class DocumentUpdate(BaseModel):
    """Manual edit payload creating a new document version."""

    content: str
    doc_type: str = "markdown"


class DriftIssueOut(BaseModel):
    """Persisted code-to-documentation drift issue."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    project_id: str
    run_id: str | None
    severity: str
    category: str
    target: str
    doc_file: str | None
    message: str
    resolved: bool
    created_at: datetime


class DriftCheckResponse(BaseModel):
    """Summary returned after running `docagent` drift check."""

    project_id: str
    error_count: int
    warning_count: int
    info_count: int
    issues: list[DriftIssueOut]


class EstimateRequest(BaseModel):
    """Request payload for pre-flight token and cost estimation."""

    project_id: str | None = None
    root_path: str | None = None
    provider: ProviderLiteral = "gemini"
    model: str | None = None


class EstimateOut(BaseModel):
    """Estimated token and USD cost breakdown."""

    provider: str
    model: str
    modules_count: int
    batches: int
    estimated_input_tokens: int
    estimated_output_tokens: int
    estimated_cost_usd: float


class EvalRunRequest(BaseModel):
    """Payload to run evaluation on the benchmark datasets."""

    datasets_dir: str = "datasets"
    provider: ProviderLiteral = "mock"
    model: str | None = None
    lang: Literal["fr", "en"] = "en"
    project_id: str | None = None


class EvalResultOut(BaseModel):
    """Evaluation scores persisted in `eval_results`."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    project_id: str | None
    dataset_name: str
    provider: str
    model: str
    endpoint_precision: float
    endpoint_recall: float
    endpoint_f1: float
    drift_detection_accuracy: float
    rouge_l: float
    details_json: str
    created_at: datetime


class ProviderInfoOut(BaseModel):
    """LLM provider availability metadata (never exposing secret API keys)."""

    name: str
    default_model: str
    env_var: str | None
    configured: bool


class DashboardStatsOut(BaseModel):
    """Aggregate platform statistics for Dashboard UI."""

    projects_count: int
    runs_count: int
    documents_count: int
    open_drift_errors: int
    health_score: int = 100
    latest_eval: EvalResultOut | None = None
    recent_runs: list[JobOut] = Field(default_factory=list)


class AskRequest(BaseModel):
    """Developer question directed to the grounded LLM code assistant."""

    question: str = Field(min_length=2, max_length=2000)
    provider: ProviderLiteral | None = None
    model: str | None = None
    lang: Literal["fr", "en"] | None = None


class TrainingStartRequest(BaseModel):
    """Payload to launch a background LoRA fine-tuning run."""

    max_train_samples: int = Field(default=128, ge=8, le=50000)
    max_eval_samples: int = Field(default=40, ge=8, le=5000)
    epochs: int = Field(default=1, ge=1, le=5)
    promote: bool = True


class Seq2SeqTrainRequest(BaseModel):
    """Payload to train the custom from-scratch Seq2Seq Transformer."""

    max_train_samples: int = Field(default=4096, ge=100, le=200000)
    max_val_samples: int = Field(default=512, ge=32, le=20000)
    epochs: int = Field(default=6, ge=1, le=30)


class AskResponse(BaseModel):
    """Grounded LLM answer citing exact IR modules and symbols."""

    answer: str
    cited_modules: list[str]
    cited_symbols: list[str]
    confidence: str
    provider: str
    model: str
    tokens: int


class ProjectHealthOut(BaseModel):
    """Documentation health score breakdown for a single project."""

    project_id: str
    score: int
    documents_count: int
    error_count: int
    warning_count: int
    has_openapi: bool
    has_architecture: bool


class ProjectHealthCheckPayload(BaseModel):
    """Optional extra metadata for OpenAPI preview responses."""

    spec: dict[str, Any]
