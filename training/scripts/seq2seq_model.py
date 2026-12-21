"""From-scratch Transformer Encoder-Decoder (Seq2Seq) for Python code summarization."""

from __future__ import annotations

import math

import torch
from torch import Tensor, nn

from training.scripts.seq2seq_tokenizer import BOS_ID, EOS_ID, PAD_ID


class PositionalEncoding(nn.Module):
    """Standard sinusoidal positional encoding (no learnable pre-trained weights)."""

    pe: Tensor

    def __init__(self, d_model: int, dropout: float = 0.1, max_len: int = 512) -> None:
        super().__init__()
        self.dropout = nn.Dropout(p=dropout)

        position = torch.arange(max_len, dtype=torch.float32).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2, dtype=torch.float32) * (-math.log(10000.0) / d_model))
        pe = torch.zeros(1, max_len, d_model, dtype=torch.float32)
        pe[0, :, 0::2] = torch.sin(position * div_term)
        pe[0, :, 1::2] = torch.cos(position * div_term)
        self.register_buffer("pe", pe)

    def forward(self, x: Tensor) -> Tensor:
        x = x + self.pe[:, : x.size(1), :]
        out: Tensor = self.dropout(x)
        return out


class CodeDocSeq2SeqTransformer(nn.Module):
    """Compact Pre-LN Transformer Encoder-Decoder trained purely from random initialization."""

    def __init__(
        self,
        vocab_size: int,
        d_model: int = 192,
        nhead: int = 6,
        num_encoder_layers: int = 3,
        num_decoder_layers: int = 3,
        dim_feedforward: int = 512,
        dropout: float = 0.1,
        max_len: int = 256,
        pad_id: int = PAD_ID,
    ) -> None:
        super().__init__()
        self.vocab_size = vocab_size
        self.d_model = d_model
        self.nhead = nhead
        self.num_encoder_layers = num_encoder_layers
        self.num_decoder_layers = num_decoder_layers
        self.dim_feedforward = dim_feedforward
        self.dropout_rate = dropout
        self.max_len = max_len
        self.pad_id = pad_id

        self.token_emb = nn.Embedding(vocab_size, d_model, padding_idx=pad_id)
        self.pos_enc = PositionalEncoding(d_model, dropout=dropout, max_len=max_len)

        enc_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=nhead,
            dim_feedforward=dim_feedforward,
            dropout=dropout,
            activation="gelu",
            batch_first=True,
            norm_first=True,
        )
        self.encoder = nn.TransformerEncoder(
            enc_layer, num_layers=num_encoder_layers, enable_nested_tensor=False
        )

        dec_layer = nn.TransformerDecoderLayer(
            d_model=d_model,
            nhead=nhead,
            dim_feedforward=dim_feedforward,
            dropout=dropout,
            activation="gelu",
            batch_first=True,
            norm_first=True,
        )
        self.decoder = nn.TransformerDecoder(dec_layer, num_layers=num_decoder_layers)
        self.final_norm = nn.LayerNorm(d_model)
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        # Weight tying cuts parameter count and improves generalization from scratch
        self.lm_head.weight = self.token_emb.weight

        self._init_weights()

    def _init_weights(self) -> None:
        for name, param in self.named_parameters():
            if param.dim() > 1 and "token_emb" not in name:
                nn.init.xavier_uniform_(param)
        nn.init.normal_(self.token_emb.weight, mean=0.0, std=self.d_model**-0.5)
        with torch.no_grad():
            self.token_emb.weight[self.pad_id].zero_()

    def encode(self, src_ids: Tensor) -> tuple[Tensor, Tensor]:
        src_pad_mask = src_ids.eq(self.pad_id)
        x = self.pos_enc(self.token_emb(src_ids) * math.sqrt(self.d_model))
        memory = self.encoder(x, src_key_padding_mask=src_pad_mask)
        return memory, src_pad_mask

    def decode(
        self,
        tgt_ids: Tensor,
        memory: Tensor,
        src_pad_mask: Tensor,
    ) -> Tensor:
        tgt_len = tgt_ids.size(1)
        tgt_pad_mask = tgt_ids.eq(self.pad_id)
        causal_mask = torch.triu(
            torch.ones(tgt_len, tgt_len, dtype=torch.bool, device=tgt_ids.device),
            diagonal=1,
        )
        y = self.pos_enc(self.token_emb(tgt_ids) * math.sqrt(self.d_model))
        dec_out = self.decoder(
            y,
            memory,
            tgt_mask=causal_mask,
            tgt_key_padding_mask=tgt_pad_mask,
            memory_key_padding_mask=src_pad_mask,
        )
        logits: Tensor = self.lm_head(self.final_norm(dec_out))
        return logits

    def forward(self, src_ids: Tensor, tgt_input_ids: Tensor) -> Tensor:
        """Compute vocabulary logits `[batch, tgt_len, vocab_size]`."""
        memory, src_pad_mask = self.encode(src_ids)
        return self.decode(tgt_input_ids, memory, src_pad_mask)

    @torch.no_grad()
    def generate_greedy(
        self,
        src_ids: Tensor,
        max_new_tokens: int = 30,
        bos_id: int = BOS_ID,
        eos_id: int = EOS_ID,
        repetition_penalty: float = 1.15,
        no_repeat_ngram_size: int = 2,
    ) -> Tensor:
        """Generate target token sequences deterministically via greedy decoding."""
        self.eval()
        batch_size = src_ids.size(0)
        device = src_ids.device
        memory, src_pad_mask = self.encode(src_ids)

        generated = torch.full((batch_size, 1), bos_id, dtype=torch.long, device=device)
        finished = torch.zeros(batch_size, dtype=torch.bool, device=device)

        for _ in range(max_new_tokens):
            logits = self.decode(generated, memory, src_pad_mask)[:, -1, :]
            logits[:, self.pad_id] = float("-inf")
            logits[:, bos_id] = float("-inf")

            if repetition_penalty > 1.0:
                for b in range(batch_size):
                    seen_tokens = torch.unique(generated[b])
                    pos_mask = logits[b, seen_tokens] > 0
                    logits[b, seen_tokens[pos_mask]] /= repetition_penalty
                    logits[b, seen_tokens[~pos_mask]] *= repetition_penalty

            # Block immediate consecutive duplicates and repeated n-grams (kills phrase loops)
            for b in range(batch_size):
                seq = [int(t) for t in generated[b].tolist() if int(t) != bos_id]
                if seq:
                    logits[b, seq[-1]] = float("-inf")
                if no_repeat_ngram_size >= 2 and len(seq) >= no_repeat_ngram_size:
                    prefix = tuple(seq[-(no_repeat_ngram_size - 1) :])
                    for i in range(len(seq) - no_repeat_ngram_size + 1):
                        if tuple(seq[i : i + no_repeat_ngram_size - 1]) == prefix:
                            logits[b, seq[i + no_repeat_ngram_size - 1]] = float("-inf")

            next_tok = logits.argmax(dim=-1)
            next_tok = torch.where(finished, torch.full_like(next_tok, eos_id), next_tok)
            generated = torch.cat([generated, next_tok.unsqueeze(1)], dim=1)
            finished = finished | next_tok.eq(eos_id)
            if bool(finished.all().item()):
                break

        return generated

    def get_architecture_config(self) -> dict[str, int | float]:
        """Return serializable hyperparameters needed to reload the model checkpoint."""
        return {
            "vocab_size": self.vocab_size,
            "d_model": self.d_model,
            "nhead": self.nhead,
            "num_encoder_layers": self.num_encoder_layers,
            "num_decoder_layers": self.num_decoder_layers,
            "dim_feedforward": self.dim_feedforward,
            "dropout": self.dropout_rate,
            "max_len": self.max_len,
            "pad_id": self.pad_id,
        }


def count_parameters(model: nn.Module) -> int:
    """Return total number of trainable parameters."""
    return sum(p.numel() for p in model.parameters() if p.requires_grad)
