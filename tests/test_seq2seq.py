"""Unit and integration tests for DocAgent's from-scratch Seq2Seq Transformer."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.main import app
from docagent.extractors.api.base import normalize_route_path
from docagent.llm.providers import CustomSeq2SeqProvider, create_provider


def test_custom_bpe_tokenizer_roundtrip(tmp_path: Path) -> None:
    """Custom BPE tokenizer trains from scratch and round-trips code/summary tokens."""
    pytest.importorskip("tokenizers")
    from training.scripts.seq2seq_tokenizer import (
        BOS_ID,
        EOS_ID,
        decode_tokens,
        encode_source,
        encode_target,
        load_custom_tokenizer,
        train_custom_bpe_tokenizer,
    )

    tok_path = tmp_path / "tokenizer.json"
    corpus = [
        "def add(a: int, b: int) -> int: return a + b",
        "Return the sum of two integers.",
        "def greet(name: str) -> str: return f'hello {name}'",
        "Build a greeting message for the given user name.",
    ] * 10
    tok = train_custom_bpe_tokenizer(corpus, output_path=tok_path, vocab_size=300, min_frequency=2)
    assert tok_path.is_file()
    loaded = load_custom_tokenizer(tok_path)
    assert loaded.get_vocab_size() == tok.get_vocab_size()

    src_ids = encode_source(loaded, "def add(a, b): return a + b", max_len=24)
    assert 0 < len(src_ids) <= 24

    tgt_ids = encode_target(loaded, "Return the sum.", max_len=24)
    assert tgt_ids[0] == BOS_ID
    assert tgt_ids[-1] == EOS_ID
    decoded = decode_tokens(loaded, tgt_ids)
    assert "sum" in decoded.lower()


def test_seq2seq_transformer_forward_and_greedy_decode() -> None:
    """From-scratch Transformer runs forward pass and greedy decoding without pre-trained weights."""
    torch = pytest.importorskip("torch")
    from training.scripts.seq2seq_model import CodeDocSeq2SeqTransformer, count_parameters
    from training.scripts.seq2seq_tokenizer import BOS_ID, PAD_ID

    model = CodeDocSeq2SeqTransformer(
        vocab_size=256,
        d_model=64,
        nhead=4,
        num_encoder_layers=2,
        num_decoder_layers=2,
        dim_feedforward=128,
        dropout=0.0,
        max_len=40,
        pad_id=PAD_ID,
    )
    assert count_parameters(model) > 0
    cfg = model.get_architecture_config()
    assert cfg["vocab_size"] == 256
    assert cfg["d_model"] == 64

    src = torch.tensor([[5, 6, 7, 8, PAD_ID]], dtype=torch.long)
    tgt_in = torch.tensor([[BOS_ID, 9, 10, PAD_ID]], dtype=torch.long)
    logits = model(src, tgt_in)
    assert logits.shape == (1, 4, 256)

    gen = model.generate_greedy(src, max_new_tokens=6, repetition_penalty=1.15, no_repeat_ngram_size=2)
    assert gen.shape[0] == 1
    assert gen.shape[1] >= 1
    assert gen.shape[1] <= 7
    # Ensure no adjacent duplicate tokens and no repeated bigrams were emitted
    seq = [int(t) for t in gen[0].tolist() if int(t) != BOS_ID]
    assert all(seq[i] != seq[i + 1] for i in range(len(seq) - 1))
    bigrams = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]
    assert len(bigrams) == len(set(bigrams))


def test_create_provider_returns_custom_seq2seq() -> None:
    """Provider factory exposes `seq2seq` mapped to CustomSeq2SeqProvider."""
    provider = create_provider("seq2seq")
    assert isinstance(provider, CustomSeq2SeqProvider)
    assert provider.provider_name == "seq2seq"
    assert provider.model == "custom-seq2seq-transformer"


def test_backend_exposes_seq2seq_provider_and_training_fields(monkeypatch: pytest.MonkeyPatch) -> None:
    """FastAPI `/providers` and `/training/overview` expose the from-scratch seq2seq status."""
    monkeypatch.setenv("DOCAGENT_DATABASE_URL", "sqlite:///:memory:")
    with TestClient(app) as client:
        prov_resp = client.get("/providers")
        assert prov_resp.status_code == 200
        names = [item["name"] for item in prov_resp.json()]
        assert "seq2seq" in names

        ov_resp = client.get("/training/overview")
        assert ov_resp.status_code == 200
        body = ov_resp.json()
        assert "seq2seq_available" in body
        assert "seq2seq_model_card" in body
        assert "seq2seq_training_summary" in body
        assert "seq2seq_evaluation" in body


def test_normalize_route_path_handles_fastapi_path_converter() -> None:
    """FastAPI `{doc_path:path}` must normalize cleanly to `{doc_path}` without nested braces."""
    assert normalize_route_path("", "/projects/{project_id}/docs/{doc_path:path}") == (
        "/projects/{project_id}/docs/{doc_path}"
    )
    assert normalize_route_path("/api", "/users/:id") == "/api/users/{id}"
    assert normalize_route_path("", "/items/<int:item_id>") == "/items/{item_id}"
