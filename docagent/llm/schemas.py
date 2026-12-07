"""Pydantic v2 structured output models required from LLM responses."""

from __future__ import annotations

from pydantic import BaseModel, Field


class SymbolDocDraft(BaseModel):
    """Natural-language documentation drafted by an LLM for a single symbol."""

    symbol_id: str = Field(description="Exact SymbolIR.id from input IR")
    summary: str = Field(description="Concise 1-2 sentence technical summary")
    usage_notes: str = Field(default="", description="Practical usage or edge-case notes")
    parameter_notes: dict[str, str] = Field(
        default_factory=dict,
        description="Descriptions keyed ONLY by existing parameter names",
    )


class ModuleDocDraft(BaseModel):
    """Structured LLM output for documenting a single module."""

    module_path: str = Field(description="Exact ModuleIR.path from input IR")
    overview: str = Field(description="Clear architectural role and responsibilities")
    key_concepts: list[str] = Field(default_factory=list)
    symbols: list[SymbolDocDraft] = Field(default_factory=list)


class ApiEndpointEnrichment(BaseModel):
    """Natural-language enrichment for a single HTTP endpoint."""

    endpoint_id: str = Field(description="Exact EndpointIR.id (e.g. 'GET /users')")
    summary: str
    description: str


class ApiEnrichDraft(BaseModel):
    """Structured LLM output for enriching API endpoints."""

    endpoints: list[ApiEndpointEnrichment] = Field(default_factory=list)


class ArchitectureDraft(BaseModel):
    """Structured LLM output for architectural narrative and conventions."""

    executive_summary: str
    layer_responsibilities: dict[str, str] = Field(default_factory=dict)
    request_flow_explanation: str
    conventions_and_decisions: list[str] = Field(default_factory=list)


class ReadmeDraft(BaseModel):
    """Structured LLM output for README sections."""

    presentation: str
    installation: str
    utilisation: str
    contribution: str


class QAAnswerDraft(BaseModel):
    """Structured LLM answer grounded in indexed SQLite/IR facts."""

    answer: str
    cited_modules: list[str] = Field(default_factory=list)
    cited_symbols: list[str] = Field(default_factory=list)
    confidence: str = "high"
