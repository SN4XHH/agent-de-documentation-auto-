"""Unit tests for LoRA dataset preprocessing, `-100` masking, promotion gate, and provider."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi.testclient import TestClient

from backend.db.models import Base
from backend.db.session import configure_database
from backend.main import app
from docagent.llm.providers import FinetunedHFProvider, create_provider
from training.scripts.config_loader import load_training_config
from training.scripts.preprocess import clean_summary, preprocess_rows, strip_docstring
from training.scripts.summarizer import clean_generation, encode_example
from training.scripts.validate import validate_run


class _FakeTokenizer:
    eos_token_id = 2

    def encode(self, text: str, add_special_tokens: bool = False) -> list[int]:
        del add_special_tokens
        return [10 + i for i, _ in enumerate(text.split())]

    def decode(self, ids: list[int], skip_special_tokens: bool = True) -> str:
        del skip_special_tokens
        return " ".join(f"tok{i}" for i in ids)

    def __call__(self, text: str, add_special_tokens: bool = False) -> dict[str, list[int]]:
        return {"input_ids": self.encode(text, add_special_tokens=add_special_tokens)}


def test_strip_docstring_ast_and_python2_fallback() -> None:
    """strip_docstring removes AST docstrings and handles Python 2 syntax without AST crash."""
    py3 = 'def add(a, b):\n    """Add two numbers."""\n    return a + b\n'
    cleaned3, ok3, reason3 = strip_docstring(py3, expected_docstring="Add two numbers.")
    assert ok3 is True
    assert reason3 == "ast"
    assert "Add two numbers." not in cleaned3
    assert "return a + b" in cleaned3

    py2 = 'def old_print(msg):\n    """Print legacy message."""\n    print msg\n'
    cleaned2, ok2, reason2 = strip_docstring(py2, expected_docstring="Print legacy message.")
    assert ok2 is True
    assert reason2 == "regex_py2"
    assert "Print legacy message." not in cleaned2
    assert "print msg" in cleaned2


def test_preprocess_rows_deduplicates_leak_free() -> None:
    """Duplicate functions appearing in test and train are kept in test only (no leakage)."""
    shared_code = 'def shared(x):\n    """Compute square."""\n    return x * x\n'
    rows = [
        {
            "repo": "r_test",
            "path": "t.py",
            "func_name": "shared",
            "code": shared_code,
            "docstring": "Compute square.",
            "summary": "compute square of input number .",
            "partition": "test",
            "url": "",
        },
        {
            "repo": "r_train",
            "path": "a.py",
            "func_name": "shared",
            "code": shared_code,
            "docstring": "Compute square.",
            "summary": "Compute square of input number.",
            "partition": "train",
            "url": "",
        },
        {
            "repo": "r_train",
            "path": "b.py",
            "func_name": "unique_fn",
            "code": 'def unique_fn(a, b):\n    """Multiply two values."""\n    val = a * b\n    return val\n',
            "docstring": "Multiply two values.",
            "summary": "multiply two numeric values",
            "partition": "valid",
            "url": "",
        },
    ]
    splits, stats = preprocess_rows(rows)
    assert len(splits["test"]) == 1
    assert len(splits["validation"]) == 1
    assert len(splits["train"]) == 0
    assert stats["duplicates_removed"] == 1
    assert clean_summary("hello world ; test .") == "Hello world; test."


def test_encode_example_masks_prompt_with_minus_100() -> None:
    """Prompt tokens are masked with -100 while target tokens + EOS remain active."""
    cfg = load_training_config()
    tok = _FakeTokenizer()
    encoded = encode_example(tok, "def f(x):\n    return x + 1", "Return x plus one.", cfg)
    assert encoded["labels"].count(-100) > 0
    assert encoded["labels"][-1] == tok.eos_token_id
    assert clean_generation("```text\nCompute sum. Extra ignored\n```") == "Compute sum."


def test_validation_gate_promotes_only_when_loss_improves(tmp_path: Path) -> None:
    """validate_run rejects promotion if eval loss does not improve and promotes when it does."""
    cfg: dict[str, Any] = {
        "model": {
            "base_model_id": "Qwen/Qwen2.5-Coder-0.5B-Instruct",
            "finetuned_dir": str(tmp_path / "finetuned"),
            "previous_dir": str(tmp_path / "previous"),
        }
    }
    run_dir = tmp_path / "run_1"
    (run_dir / "adapter").mkdir(parents=True)
    (run_dir / "adapter" / "adapter_config.json").write_text("{}", encoding="utf-8")

    bad = validate_run(
        {"run_id": "r1", "base_eval_loss": 2.5, "finetuned_eval_loss": 2.7},
        ["Good sentence."],
        run_dir,
        cfg,
        promote=True,
    )
    assert bad["valid"] is False
    assert bad["promoted"] is False

    good = validate_run(
        {"run_id": "r1", "base_eval_loss": 2.5, "finetuned_eval_loss": 1.9, "train_samples": 64},
        ["Good sentence."],
        run_dir,
        cfg,
        promote=True,
    )
    assert good["valid"] is True
    assert good["promoted"] is True
    assert (tmp_path / "finetuned" / "model_card.json").is_file()


def test_finetuned_provider_factory_and_training_overview_route(tmp_path: Path) -> None:
    """create_provider('finetuned') instantiates FinetunedHFProvider and /training/overview works."""
    prov = create_provider("finetuned")
    assert isinstance(prov, FinetunedHFProvider)

    engine = configure_database(f"sqlite:///{(tmp_path / 'tr.db').as_posix()}")
    Base.metadata.create_all(bind=engine)
    client = TestClient(app)

    provs = client.get("/providers").json()
    assert any(p["name"] == "finetuned" for p in provs)
    overview = client.get("/training/overview")
    assert overview.status_code == 200
    assert "adapter_available" in overview.json()
