"""Analyzer registry dispatching scanned files to language-specific analyzers."""

from __future__ import annotations

from docagent.analyzers.base import BaseAnalyzer
from docagent.analyzers.go_analyzer import GoAnalyzer
from docagent.analyzers.java_analyzer import JavaAnalyzer
from docagent.analyzers.python_analyzer import PythonAnalyzer
from docagent.analyzers.ts_js_analyzer import TypeScriptJavaScriptAnalyzer
from docagent.ir.models import Language, ModuleIR
from docagent.scanner.scanner import ScannedFile


class AnalyzerRegistry:
    """Registry mapping each supported Language to its BaseAnalyzer instance."""

    def __init__(self) -> None:
        """Instantiate default analyzers for Python, TypeScript, JavaScript, Go, and Java."""
        self._analyzers: dict[Language, BaseAnalyzer] = {
            Language.PYTHON: PythonAnalyzer(),
            Language.TYPESCRIPT: TypeScriptJavaScriptAnalyzer(Language.TYPESCRIPT),
            Language.JAVASCRIPT: TypeScriptJavaScriptAnalyzer(Language.JAVASCRIPT),
            Language.GO: GoAnalyzer(),
            Language.JAVA: JavaAnalyzer(),
        }

    def get(self, language: Language) -> BaseAnalyzer | None:
        """Return the analyzer registered for `language`, if any."""
        return self._analyzers.get(language)

    def analyze(self, file_info: ScannedFile) -> ModuleIR:
        """Analyze a single scanned file using its matching language analyzer."""
        analyzer = self.get(file_info.language)
        if analyzer is None:
            raise ValueError(f"Unsupported language: {file_info.language}")
        return analyzer.analyze_file(file_info)

    def analyze_many(self, files: list[ScannedFile]) -> list[ModuleIR]:
        """Analyze all scanned files in deterministic path order."""
        modules = [self.analyze(f) for f in sorted(files, key=lambda item: item.relative_path)]
        modules.sort(key=lambda m: m.path)
        return modules
