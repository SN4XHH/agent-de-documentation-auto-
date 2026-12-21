# tests.test_evaluation

> **Chemin** : `tests/test_evaluation.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 29

## Aperçu

Unit tests for evaluation service (precision, recall, drift accuracy, and ROUGE-L).


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `backend.services.eval_service` | `from_import` | compute_rouge_l, run_benchmark_evaluation | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `test_rouge_l_computation` (`function`)

```python
def test_rouge_l_computation() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_evaluation.py#L10-L18`

ROUGE-L computes expected LCS F1 scores.


> Signature : `def test_rouge_l_computation() -> None`






---

### `test_benchmark_evaluation_over_datasets` (`function`)

```python
def test_benchmark_evaluation_over_datasets() -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_evaluation.py#L21-L29`

Benchmark evaluation scores endpoint precision/recall, drift accuracy, and ROUGE-L on 3 datasets.


> Signature : `def test_benchmark_evaluation_over_datasets() -> None`






---

