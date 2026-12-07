"""Registry orchestrating all framework-specific HTTP API extractors."""

from __future__ import annotations

from docagent.extractors.api.base import BaseAPIExtractor
from docagent.extractors.api.express_extractor import ExpressExtractor
from docagent.extractors.api.fastapi_extractor import FastAPIExtractor
from docagent.extractors.api.flask_extractor import FlaskExtractor
from docagent.extractors.api.nestjs_extractor import NestJSExtractor
from docagent.extractors.api.spring_extractor import SpringExtractor
from docagent.ir.models import EndpointIR, ModuleIR


class APIExtractorRegistry:
    """Runs all registered API framework extractors against analyzed modules."""

    def __init__(self, extractors: list[BaseAPIExtractor] | None = None) -> None:
        """Initialize the registry with FastAPI, Flask, Express, NestJS, and Spring extractors."""
        self._extractors: list[BaseAPIExtractor] = extractors or [
            FastAPIExtractor(),
            FlaskExtractor(),
            ExpressExtractor(),
            NestJSExtractor(),
            SpringExtractor(),
        ]

    def extract_for_module(self, module: ModuleIR, source: str) -> list[EndpointIR]:
        """Extract and deduplicate EndpointIRs for a single module."""
        seen: dict[str, EndpointIR] = {}
        for extractor in self._extractors:
            for ep in extractor.extract(module, source):
                seen[ep.id] = ep
        results = sorted(seen.values(), key=lambda e: (e.path, e.method.value, e.handler_name))
        module.endpoints = results
        return results
