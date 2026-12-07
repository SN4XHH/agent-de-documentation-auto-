"""Shared tree-sitter helpers across language analyzers."""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Language as TSLanguage
from tree_sitter import Node, Parser


def make_parser(raw_language: Any) -> Parser:
    """Create a tree-sitter Parser compatible with tree-sitter >= 0.21/0.22."""
    ts_lang = raw_language if isinstance(raw_language, TSLanguage) else TSLanguage(raw_language)
    try:
        return Parser(ts_lang)
    except TypeError:  # pragma: no cover - tree-sitter 0.21 compatibility
        parser = Parser()
        parser.set_language(ts_lang)  # type: ignore[attr-defined]
        return parser


def node_text(node: Node | None, source_bytes: bytes) -> str:
    """Return UTF-8 text covered by a tree-sitter node."""
    if node is None:
        return ""
    return source_bytes[node.start_byte : node.end_byte].decode("utf-8", errors="replace")


def clean_doc_comment(raw: str) -> str:
    """Strip comment delimiters (/** */, //, #) and normalize whitespace."""
    text = raw.strip()
    if text.startswith("/*"):
        text = re.sub(r"^/\*+\s*", "", text)
        text = re.sub(r"\s*\*+/$", "", text)
        lines = [re.sub(r"^\s*\*\s?", "", line) for line in text.splitlines()]
        return "\n".join(lines).strip()
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("///"):
            lines.append(stripped[3:].strip())
        elif stripped.startswith("//"):
            lines.append(stripped[2:].strip())
        elif stripped.startswith("#"):
            lines.append(stripped[1:].strip())
        else:
            lines.append(stripped)
    return "\n".join(lines).strip()


def extract_preceding_comments(node: Node, source_bytes: bytes) -> str | None:
    """Collect adjacent comment sibling nodes directly preceding `node`."""
    comments: list[str] = []
    prev = node.prev_named_sibling
    expected_line = node.start_point[0]

    while prev is not None and "comment" in prev.type:
        if expected_line - prev.end_point[0] <= 1:
            comments.append(clean_doc_comment(node_text(prev, source_bytes)))
            expected_line = prev.start_point[0]
            prev = prev.prev_named_sibling
        else:
            break

    if not comments:
        return None
    comments.reverse()
    joined = "\n".join(c for c in comments if c)
    return joined or None


def walk_nodes(root: Node) -> list[Node]:
    """Perform iterative pre-order traversal of all nodes in a syntax tree."""
    result: list[Node] = []
    stack: list[Node] = [root]
    while stack:
        current = stack.pop()
        result.append(current)
        stack.extend(reversed(current.children))
    return result
