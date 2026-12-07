"""Unit tests for Python, TypeScript/JavaScript, Go, and Java analyzers."""

from __future__ import annotations

from pathlib import Path

from docagent.analyzers.registry import AnalyzerRegistry
from docagent.ir.models import Language, LayerKind, SymbolKind, Visibility
from docagent.scanner.scanner import ScannedFile, compute_sha256


def _make_scanned(tmp_path: Path, rel_path: str, content: str, language: Language) -> ScannedFile:
    full = tmp_path / rel_path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content, encoding="utf-8")
    return ScannedFile(
        absolute_path=full,
        relative_path=rel_path,
        language=language,
        sha256=compute_sha256(content.encode("utf-8")),
        size_bytes=len(content.encode("utf-8")),
    )


def test_python_analyzer_extracts_symbols_schemas_and_deps(tmp_path: Path) -> None:
    """PythonAnalyzer extracts functions, Pydantic models, docstrings, and imports."""
    code = '''"""User domain models and helpers."""

from typing import Optional
from pydantic import BaseModel, Field

MAX_RETRIES: int = 3


class UserCreate(BaseModel):
    """Payload to create a user."""

    email: str = Field(..., description="User email")
    age: Optional[int] = None

    def display(self) -> str:
        """Return display label."""
        return self.email


async def fetch_user(user_id: int, include_roles: bool = False) -> Optional[UserCreate]:
    """Fetch a user by ID.

    Args:
        user_id: Numeric identifier.
        include_roles: Whether to load roles.
    """
    return None
'''
    scanned = _make_scanned(tmp_path, "app/services/users.py", code, Language.PYTHON)
    module = AnalyzerRegistry().analyze(scanned)

    assert module.layer == LayerKind.SERVICE
    assert module.docstring == "User domain models and helpers."
    assert len(module.dependencies) == 2
    assert len(module.schemas) == 1
    assert module.schemas[0].name == "UserCreate"
    assert module.schemas[0].kind == "pydantic"
    assert [f.name for f in module.schemas[0].fields] == ["email", "age"]
    assert module.schemas[0].fields[0].required is True
    assert module.schemas[0].fields[1].required is False

    fn = next(s for s in module.symbols if s.name == "fetch_user")
    assert fn.is_async is True
    assert fn.return_type == "Optional[UserCreate]"
    assert [p.name for p in fn.parameters] == ["user_id", "include_roles"]
    assert fn.parameters[0].description == "Numeric identifier."


def test_python_analyzer_syntax_error_tolerance(tmp_path: Path) -> None:
    """Broken Python files fall back to tree-sitter and never crash."""
    broken = "def valid_part(x: int) -> int:\n    return x\n\ndef broken(:\n    pass\n"
    scanned = _make_scanned(tmp_path, "broken.py", broken, Language.PYTHON)
    module = AnalyzerRegistry().analyze(scanned)

    assert module.parse_errors
    assert any(s.name == "valid_part" for s in module.symbols)


def test_typescript_analyzer_extracts_interfaces_classes_and_functions(tmp_path: Path) -> None:
    """TypeScriptJavaScriptAnalyzer parses TS interfaces, classes, and exported functions."""
    ts_code = """import { Request } from 'express';

/** User DTO interface. */
export interface UserDto {
  id: number;
  name?: string;
}

export class UserService {
  async getUser(id: number): Promise<UserDto> {
    return { id };
  }
}

export function formatName(first: string, last?: string): string {
  return `${first} ${last ?? ''}`.trim();
}
"""
    scanned = _make_scanned(tmp_path, "src/services/user.ts", ts_code, Language.TYPESCRIPT)
    module = AnalyzerRegistry().analyze(scanned)

    assert module.layer == LayerKind.SERVICE
    assert any(d.target_module == "express" for d in module.dependencies)
    assert any(sc.name == "UserDto" and sc.kind == "ts_interface" for sc in module.schemas)
    cls = next(s for s in module.symbols if s.name == "UserService")
    assert cls.visibility == Visibility.PUBLIC
    assert any(m.name == "getUser" and m.is_async for m in cls.children)
    fn = next(s for s in module.symbols if s.name == "formatName")
    assert fn.return_type == "string"
    assert fn.parameters[1].required is False


def test_go_analyzer_extracts_structs_and_methods(tmp_path: Path) -> None:
    """GoAnalyzer extracts structs, functions, receiver methods, and visibility."""
    go_code = """package user

import (
\t"context"
\t"fmt"
)

// User represents a domain user.
type User struct {
\tID    int64
\tEmail *string
}

// NewUser builds a user.
func NewUser(ctx context.Context, id int64) *User {
\tfmt.Println(id)
\treturn &User{ID: id}
}

func (u *User) helper() string {
\treturn "ok"
}
"""
    scanned = _make_scanned(tmp_path, "internal/models/user.go", go_code, Language.GO)
    module = AnalyzerRegistry().analyze(scanned)

    assert module.layer == LayerKind.DOMAIN
    assert len(module.dependencies) == 2
    assert any(sc.name == "User" and sc.kind == "go_struct" for sc in module.schemas)
    pub_fn = next(s for s in module.symbols if s.name == "NewUser")
    assert pub_fn.visibility == Visibility.PUBLIC
    priv_method = next(s for s in module.symbols if s.kind == SymbolKind.METHOD)
    assert priv_method.qualified_name == "User.helper"
    assert priv_method.visibility == Visibility.INTERNAL


def test_java_analyzer_extracts_classes_annotations_and_methods(tmp_path: Path) -> None:
    """JavaAnalyzer extracts annotated classes, methods, and DTO fields."""
    java_code = """package com.example.api;

import org.springframework.web.bind.annotation.RestController;

/** User controller. */
@RestController
public class UserController {
    private String serviceName;

    public String getUser(Long id) {
        return "user";
    }
}
"""
    scanned = _make_scanned(tmp_path, "src/controllers/UserController.java", java_code, Language.JAVA)
    module = AnalyzerRegistry().analyze(scanned)

    assert module.layer == LayerKind.API
    assert len(module.dependencies) == 1
    cls = next(s for s in module.symbols if s.name == "UserController")
    assert "@RestController" in cls.decorators
    assert cls.visibility == Visibility.PUBLIC
    assert any(m.name == "getUser" for m in cls.children)
