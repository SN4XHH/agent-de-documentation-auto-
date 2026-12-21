"""Concrete LLMProvider implementations: Gemini, OpenAI, Anthropic, Ollama, and Mock."""

from __future__ import annotations

import json
import os
import re
from typing import Any

import httpx

from docagent.llm.base import LLMProvider, LLMResponse, estimate_tokens


class GeminiProvider(LLMProvider):
    """Google Gemini API provider (default DocAgent provider)."""

    provider_name = "gemini"
    default_model = "gemini-2.5-flash"

    def __init__(
        self,
        model: str | None = None,
        api_key: str | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize GeminiProvider using GEMINI_API_KEY from environment."""
        super().__init__(model=model, **kwargs)
        self._api_key = api_key or os.getenv("GEMINI_API_KEY", "")

    def _complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        if not self._api_key:
            raise RuntimeError("Missing GEMINI_API_KEY environment variable.")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self._api_key}"
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": {
                "temperature": self.temperature,
                "responseMimeType": "application/json",
            },
        }
        with httpx.Client(timeout=self.timeout_seconds) as client:
            resp = client.post(url, json=payload)
            resp.raise_for_status()
            data = resp.json()

        candidates = data.get("candidates", [])
        text = ""
        if candidates:
            parts = candidates[0].get("content", {}).get("parts", [])
            text = "".join(part.get("text", "") for part in parts)
        usage = data.get("usageMetadata", {})
        return LLMResponse(
            content=text,
            input_tokens=int(usage.get("promptTokenCount", estimate_tokens(system_prompt + user_prompt))),
            output_tokens=int(usage.get("candidatesTokenCount", estimate_tokens(text))),
            model=self.model,
            provider=self.provider_name,
        )


class OpenAIProvider(LLMProvider):
    """OpenAI Chat Completions provider."""

    provider_name = "openai"
    default_model = "gpt-4o-mini"

    def __init__(
        self,
        model: str | None = None,
        api_key: str | None = None,
        base_url: str = "https://api.openai.com/v1",
        **kwargs: Any,
    ) -> None:
        """Initialize OpenAIProvider using OPENAI_API_KEY from environment."""
        super().__init__(model=model, **kwargs)
        self._api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self._base_url = base_url.rstrip("/")

    def _complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        if not self._api_key:
            raise RuntimeError("Missing OPENAI_API_KEY environment variable.")
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "temperature": self.temperature,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        with httpx.Client(timeout=self.timeout_seconds) as client:
            resp = client.post(f"{self._base_url}/chat/completions", headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()

        text = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})
        return LLMResponse(
            content=text,
            input_tokens=int(usage.get("prompt_tokens", estimate_tokens(system_prompt + user_prompt))),
            output_tokens=int(usage.get("completion_tokens", estimate_tokens(text))),
            model=self.model,
            provider=self.provider_name,
        )


class AnthropicProvider(LLMProvider):
    """Anthropic Messages API provider."""

    provider_name = "anthropic"
    default_model = "claude-3-5-sonnet-latest"

    def __init__(
        self,
        model: str | None = None,
        api_key: str | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize AnthropicProvider using ANTHROPIC_API_KEY from environment."""
        super().__init__(model=model, **kwargs)
        self._api_key = api_key or os.getenv("ANTHROPIC_API_KEY", "")

    def _complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        if not self._api_key:
            raise RuntimeError("Missing ANTHROPIC_API_KEY environment variable.")
        headers = {
            "x-api-key": self._api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        payload = {
            "model": self.model,
            "max_tokens": 4096,
            "temperature": self.temperature,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        with httpx.Client(timeout=self.timeout_seconds) as client:
            resp = client.post("https://api.anthropic.com/v1/messages", headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()

        blocks = data.get("content", [])
        text = "".join(b.get("text", "") for b in blocks if b.get("type") == "text")
        usage = data.get("usage", {})
        return LLMResponse(
            content=text,
            input_tokens=int(usage.get("input_tokens", estimate_tokens(system_prompt + user_prompt))),
            output_tokens=int(usage.get("output_tokens", estimate_tokens(text))),
            model=self.model,
            provider=self.provider_name,
        )


class OllamaProvider(LLMProvider):
    """Local Ollama provider for offline / on-premise LLM execution."""

    provider_name = "ollama"
    default_model = "llama3.1"

    def __init__(
        self,
        model: str | None = None,
        base_url: str | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize OllamaProvider using OLLAMA_BASE_URL (default http://localhost:11434)."""
        super().__init__(model=model, **kwargs)
        resolved_url = base_url if base_url is not None else os.getenv("OLLAMA_BASE_URL")
        self._base_url = (resolved_url or "http://localhost:11434").rstrip("/")

    def _complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        payload = {
            "model": self.model,
            "stream": False,
            "format": "json",
            "options": {"temperature": self.temperature},
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        with httpx.Client(timeout=self.timeout_seconds) as client:
            resp = client.post(f"{self._base_url}/api/chat", json=payload)
            resp.raise_for_status()
            data = resp.json()

        text = data.get("message", {}).get("content", "{}")
        return LLMResponse(
            content=text,
            input_tokens=int(data.get("prompt_eval_count", estimate_tokens(system_prompt + user_prompt))),
            output_tokens=int(data.get("eval_count", estimate_tokens(text))),
            model=self.model,
            provider=self.provider_name,
        )


class MockLLMProvider(LLMProvider):
    """Deterministic offline LLM provider grounded strictly in input IR JSON."""

    provider_name = "mock"
    default_model = "mock-deterministic"

    def __init__(
        self,
        model: str | None = None,
        scripted_responses: list[str] | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize MockLLMProvider, optionally with scripted responses for retry testing."""
        kwargs.setdefault("requests_per_minute", 10_000)
        super().__init__(model=model, **kwargs)
        self._scripted = list(scripted_responses or [])
        self.prompts_seen: list[str] = []

    def _complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        self.prompts_seen.append(user_prompt)
        content = (
            self._scripted.pop(0)
            if self._scripted
            else self._synthesize_from_prompt(system_prompt, user_prompt)
        )
        return LLMResponse(
            content=content,
            input_tokens=estimate_tokens(system_prompt + user_prompt),
            output_tokens=estimate_tokens(content),
            model=self.model,
            provider=self.provider_name,
        )

    def _synthesize_from_prompt(self, system_prompt: str, user_prompt: str) -> str:
        """Synthesize valid structured JSON strictly from the embedded IR payload."""
        is_fr = "TARGET_LANG=en" not in user_prompt
        payload = self._extract_embedded_json(user_prompt)

        if "module_doc_v1" in system_prompt:
            return json.dumps(self._build_module_doc(payload, is_fr=is_fr), ensure_ascii=False)
        if "api_enrich_v1" in system_prompt:
            return json.dumps(self._build_api_enrich(payload, is_fr=is_fr), ensure_ascii=False)
        if "architecture_v1" in system_prompt:
            return json.dumps(self._build_architecture(payload, is_fr=is_fr), ensure_ascii=False)
        if "readme_v1" in system_prompt:
            return json.dumps(self._build_readme(payload, is_fr=is_fr), ensure_ascii=False)
        if "qa_v1" in system_prompt:
            return json.dumps(self._build_qa(payload, is_fr=is_fr), ensure_ascii=False)
        return "{}"

    @staticmethod
    def _extract_embedded_json(user_prompt: str) -> dict[str, Any]:
        """Parse the IR_JSON or CONTEXT_JSON block embedded inside a user prompt."""
        match = re.search(r"(?:IR_JSON|CONTEXT_JSON):\s*(\{.*\})", user_prompt, re.DOTALL)
        if not match:
            return {}
        try:
            loaded = json.loads(match.group(1))
            return loaded if isinstance(loaded, dict) else {}
        except json.JSONDecodeError:
            return {}

    @staticmethod
    def _build_module_doc(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]:
        mod_path = str(payload.get("path", "module"))
        layer = str(payload.get("layer", "unknown"))
        language = str(payload.get("language", "python"))
        raw_symbols = payload.get("symbols", [])
        doc = payload.get("docstring")

        if doc:
            overview = str(doc)
        elif is_fr:
            overview = (
                f"Module `{mod_path}` ({language}) appartenant à la couche `{layer}`. "
                f"Expose {len(raw_symbols)} symbole(s) analysé(s) statiquement."
            )
        else:
            overview = (
                f"Module `{mod_path}` ({language}) in the `{layer}` layer. "
                f"Exposes {len(raw_symbols)} statically analyzed symbol(s)."
            )

        sym_drafts: list[dict[str, Any]] = []
        for sym in raw_symbols:
            if not isinstance(sym, dict):
                continue
            sid = str(sym.get("id", ""))
            sname = str(sym.get("name", ""))
            sdoc = sym.get("docstring")
            params = sym.get("parameters", [])
            param_notes = {
                str(p["name"]): (
                    str(p.get("description"))
                    if p.get("description")
                    else (
                        f"Paramètre `{p['name']}` ({p.get('type_annotation') or 'non typé'})."
                        if is_fr
                        else f"Parameter `{p['name']}` ({p.get('type_annotation') or 'untyped'})."
                    )
                )
                for p in params
                if isinstance(p, dict) and "name" in p
            }
            summary = (
                str(sdoc).splitlines()[0]
                if sdoc
                else (
                    f"Symbole `{sname}` ({sym.get('kind', 'symbol')})."
                    if is_fr
                    else f"Symbol `{sname}` ({sym.get('kind', 'symbol')})."
                )
            )
            sym_drafts.append(
                {
                    "symbol_id": sid,
                    "summary": summary,
                    "usage_notes": f"Signature : `{sym.get('signature', sname)}`",
                    "parameter_notes": param_notes,
                }
            )
            for child in sym.get("children", []):
                if isinstance(child, dict):
                    csid = str(child.get("id", ""))
                    cname = str(child.get("qualified_name", child.get("name", "")))
                    cdoc = child.get("docstring")
                    cparams = child.get("parameters", [])
                    sym_drafts.append(
                        {
                            "symbol_id": csid,
                            "summary": (
                                str(cdoc).splitlines()[0]
                                if cdoc
                                else (f"Membre `{cname}`." if is_fr else f"Member `{cname}`.")
                            ),
                            "usage_notes": f"Signature : `{child.get('signature', cname)}`",
                            "parameter_notes": {
                                str(cp["name"]): str(cp.get("description") or f"Paramètre `{cp['name']}`.")
                                for cp in cparams
                                if isinstance(cp, dict) and "name" in cp
                            },
                        }
                    )

        return {
            "module_path": mod_path,
            "overview": overview,
            "key_concepts": [f"layer:{layer}", f"language:{language}"],
            "symbols": sym_drafts,
        }

    @staticmethod
    def _build_api_enrich(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]:
        eps = payload.get("endpoints", [])
        enriched: list[dict[str, str]] = []
        for ep in eps:
            if not isinstance(ep, dict):
                continue
            eid = str(ep.get("id", ""))
            summary = str(ep.get("summary") or eid)
            desc = str(
                ep.get("description")
                or (
                    f"Endpoint géré par `{ep.get('handler_name', 'handler')}` ({ep.get('framework', 'api')})."
                    if is_fr
                    else f"Endpoint handled by `{ep.get('handler_name', 'handler')}` ({ep.get('framework', 'api')})."
                )
            )
            enriched.append({"endpoint_id": eid, "summary": summary, "description": desc})
        return {"endpoints": enriched}

    @staticmethod
    def _build_architecture(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]:
        pname = str(payload.get("project_name", "Project"))
        layers = payload.get("layers", {})
        mod_count = payload.get("modules_count", 0)
        ep_count = payload.get("endpoints_count", 0)
        if is_fr:
            return {
                "executive_summary": (
                    f"{pname} est structuré autour de {mod_count} module(s) répartis en {len(layers)} couche(s) "
                    f"et expose {ep_count} endpoint(s) HTTP."
                ),
                "layer_responsibilities": {
                    str(k): f"Contient {len(v)} module(s) dédiés à la couche `{k}`." for k, v in layers.items()
                },
                "request_flow_explanation": (
                    "Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service "
                    "et s'appuient sur les schémas de domaine et la couche Données."
                ),
                "conventions_and_decisions": [
                    "Séparation explicite en couches (API, Service, Domaine, Données).",
                    "Contratsby/Schémas fortement typés extraits statiquement.",
                ],
            }
        return {
            "executive_summary": (
                f"{pname} is organized across {mod_count} module(s) in {len(layers)} architectural layer(s) "
                f"exposing {ep_count} HTTP endpoint(s)."
            ),
            "layer_responsibilities": {
                str(k): f"Contains {len(v)} module(s) belonging to the `{k}` layer." for k, v in layers.items()
            },
            "request_flow_explanation": (
                "Incoming HTTP requests enter the API layer, delegate business logic to the Service layer, "
                "and exchange typed Domain/Data models."
            ),
            "conventions_and_decisions": [
                "Explicit layered separation (API, Service, Domain, Data).",
                "Strongly typed data contracts extracted statically.",
            ],
        }

    @staticmethod
    def _build_readme(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]:
        pname = str(payload.get("project_name", "Project"))
        langs = ", ".join(payload.get("languages", [])) or "Python"
        if is_fr:
            return {
                "presentation": (
                    f"**{pname}** est un projet logiciel développé en {langs}, "
                    "documenté automatiquement par DocAgent."
                ),
                "installation": (
                    "Installez les dépendances du projet puis configurez "
                    "les variables d'environnement requises (`.env`)."
                ),
                "utilisation": (
                    "Exécutez le point d'entrée principal du projet ou consultez "
                    "la documentation API dans `docs/api/README.md`."
                ),
                "contribution": (
                    "Créez une branche, ajoutez des tests unitaires et vérifiez "
                    "la cohérence documentaire avec `docagent check`."
                ),
            }
        return {
            "presentation": f"**{pname}** is a software project written in {langs}, automatically documented by DocAgent.",
            "installation": "Install project dependencies and configure required environment variables (`.env`).",
            "utilisation": "Run the main project entry point or consult the API documentation in `docs/api/README.md`.",
            "contribution": "Open a branch, add unit tests, and validate documentation consistency with `docagent check`.",
        }

    @staticmethod
    def _build_qa(payload: dict[str, Any], is_fr: bool) -> dict[str, Any]:
        modules = payload.get("matching_modules", [])
        symbols = payload.get("matching_symbols", [])
        endpoints = payload.get("matching_endpoints", [])
        schemas = payload.get("matching_schemas", [])
        stats = payload.get("counts", {})

        mod_paths = [str(m.get("path", "")) for m in modules if isinstance(m, dict)]
        sym_names = [str(s.get("qualified_name", "")) for s in symbols if isinstance(s, dict)]
        ep_labels = [f"{e.get('method', '')} {e.get('path', '')}" for e in endpoints if isinstance(e, dict)]
        schema_names = [str(sc.get("name", "")) for sc in schemas if isinstance(sc, dict)]

        if is_fr:
            parts = [
                f"Analyse basée sur l'index SQLite ({stats.get('modules', 0)} modules, "
                f"{stats.get('symbols', 0)} symboles, {stats.get('endpoints', 0)} endpoints)."
            ]
            if mod_paths:
                parts.append(f"Modules pertinents : {', '.join(mod_paths[:6])}.")
            if sym_names:
                parts.append(f"Symboles correspondants : {', '.join(sym_names[:8])}.")
            if ep_labels:
                parts.append(f"Endpoints API : {', '.join(ep_labels[:6])}.")
            if schema_names:
                parts.append(f"Schémas de données : {', '.join(schema_names[:6])}.")
            answer = " ".join(parts)
        else:
            parts = [
                f"Grounded in SQLite index ({stats.get('modules', 0)} modules, "
                f"{stats.get('symbols', 0)} symbols, {stats.get('endpoints', 0)} endpoints)."
            ]
            if mod_paths:
                parts.append(f"Relevant modules: {', '.join(mod_paths[:6])}.")
            if sym_names:
                parts.append(f"Matching symbols: {', '.join(sym_names[:8])}.")
            if ep_labels:
                parts.append(f"API endpoints: {', '.join(ep_labels[:6])}.")
            if schema_names:
                parts.append(f"Data schemas: {', '.join(schema_names[:6])}.")
            answer = " ".join(parts)

        return {
            "answer": answer,
            "cited_modules": mod_paths[:8],
            "cited_symbols": sym_names[:8],
            "confidence": "high" if (mod_paths or sym_names or ep_labels) else "medium",
        }


class FinetunedHFProvider(MockLLMProvider):
    """Local fine-tuned Qwen2.5-Coder-0.5B LoRA provider grounded strictly in IR facts."""

    provider_name = "finetuned"
    default_model = "qwen2.5-coder-0.5b-lora"

    @staticmethod
    def is_available() -> bool:
        """Return True if the promoted LoRA adapter and runtime dependencies exist."""
        from docagent.llm.local_hf import LocalFinetunedService

        return LocalFinetunedService.is_available()

    def _synthesize_from_prompt(self, system_prompt: str, user_prompt: str) -> str:
        """Keep static IR keys deterministic while enriching Python descriptions via LoRA."""
        is_fr = "TARGET_LANG=en" not in user_prompt
        payload = self._extract_embedded_json(user_prompt)

        if "module_doc_v1" in system_prompt:
            skeleton = self._build_module_doc(payload, is_fr=is_fr)
            from docagent.llm.local_hf import LocalFinetunedService, local_hf_service

            lang = str(payload.get("language", "python"))
            if lang == "python" and LocalFinetunedService.is_available():
                raw_symbols = payload.get("symbols", [])
                code_snippets = [str(s.get("signature", "")) for s in raw_symbols if isinstance(s, dict)][:8]
                if code_snippets:
                    try:
                        mod_desc = local_hf_service.describe_code("\n".join(code_snippets), kind="module")
                        if mod_desc:
                            skeleton["overview"] = mod_desc
                    except Exception:
                        pass

                sig_by_id: dict[str, tuple[str, str]] = {}
                for s in raw_symbols:
                    if isinstance(s, dict):
                        sig_by_id[str(s.get("id", ""))] = (str(s.get("signature", "")), str(s.get("kind", "function")))
                        for c in s.get("children", []):
                            if isinstance(c, dict):
                                sig_by_id[str(c.get("id", ""))] = (
                                    str(c.get("signature", "")),
                                    str(c.get("kind", "function")),
                                )

                for sym_item in skeleton.get("symbols", []):
                    sid = str(sym_item.get("symbol_id", ""))
                    sig, kind = sig_by_id.get(sid, ("", "function"))
                    if sig and kind in {"function", "method", "class"}:
                        try:
                            desc = local_hf_service.describe_code(sig, kind=kind)
                            if desc:
                                sym_item["summary"] = desc
                        except Exception:
                            pass
            return json.dumps(skeleton, ensure_ascii=False)

        return super()._synthesize_from_prompt(system_prompt, user_prompt)


class CustomSeq2SeqProvider(MockLLMProvider):
    """From-scratch Transformer Seq2Seq provider (zero pre-trained LLM weights)."""

    provider_name = "seq2seq"
    default_model = "custom-seq2seq-transformer"

    @staticmethod
    def is_available() -> bool:
        """Return True if the custom Seq2Seq checkpoint and tokenizer exist."""
        from docagent.llm.local_seq2seq import LocalSeq2SeqService

        return LocalSeq2SeqService.is_available()

    def _synthesize_from_prompt(self, system_prompt: str, user_prompt: str) -> str:
        """Keep IR facts deterministic while summarizing Python code via our custom Seq2Seq model."""
        is_fr = "TARGET_LANG=en" not in user_prompt
        payload = self._extract_embedded_json(user_prompt)

        if "module_doc_v1" in system_prompt:
            skeleton = self._build_module_doc(payload, is_fr=is_fr)
            from docagent.llm.local_seq2seq import LocalSeq2SeqService, local_seq2seq_service

            lang = str(payload.get("language", "python"))
            if lang == "python" and LocalSeq2SeqService.is_available():
                raw_symbols = payload.get("symbols", [])
                code_snippets = [str(s.get("signature", "")) for s in raw_symbols if isinstance(s, dict)][:8]
                if code_snippets:
                    try:
                        mod_desc = local_seq2seq_service.describe_code("\n".join(code_snippets))
                        if mod_desc:
                            skeleton["overview"] = mod_desc
                    except Exception:
                        pass

                sig_by_id: dict[str, tuple[str, str]] = {}
                for s in raw_symbols:
                    if isinstance(s, dict):
                        sig_by_id[str(s.get("id", ""))] = (str(s.get("signature", "")), str(s.get("kind", "function")))
                        for c in s.get("children", []):
                            if isinstance(c, dict):
                                sig_by_id[str(c.get("id", ""))] = (
                                    str(c.get("signature", "")),
                                    str(c.get("kind", "function")),
                                )

                for sym_item in skeleton.get("symbols", []):
                    sid = str(sym_item.get("symbol_id", ""))
                    sig, kind = sig_by_id.get(sid, ("", "function"))
                    if sig and kind in {"function", "method", "class"}:
                        try:
                            desc = local_seq2seq_service.describe_code(sig)
                            if desc:
                                sym_item["summary"] = desc
                        except Exception:
                            pass
            return json.dumps(skeleton, ensure_ascii=False)

        return super()._synthesize_from_prompt(system_prompt, user_prompt)


def create_provider(
    provider_name: str,
    model: str | None = None,
    temperature: float = 0.0,
    requests_per_minute: int = 30,
    max_retries: int = 3,
    timeout_seconds: float = 60.0,
) -> LLMProvider:
    """Factory instantiating the configured LLMProvider implementation."""
    common: dict[str, Any] = {
        "model": model,
        "temperature": temperature,
        "requests_per_minute": requests_per_minute,
        "max_retries": max_retries,
        "timeout_seconds": timeout_seconds,
    }
    if provider_name == "gemini":
        return GeminiProvider(**common)
    if provider_name == "openai":
        return OpenAIProvider(**common)
    if provider_name == "anthropic":
        return AnthropicProvider(**common)
    if provider_name == "ollama":
        return OllamaProvider(**common)
    if provider_name == "finetuned":
        return FinetunedHFProvider(**common)
    if provider_name == "seq2seq":
        return CustomSeq2SeqProvider(**common)
    if provider_name == "mock":
        return MockLLMProvider(**common)
    raise ValueError(f"Unsupported LLM provider: {provider_name}")
