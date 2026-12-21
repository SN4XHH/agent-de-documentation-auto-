# tests.test_e2e_cli

> **Chemin** : `tests/test_e2e_cli.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 290

## Aperçu

End-to-end CLI tests covering all acceptance criteria, fixtures, and providers.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `docagent.cli` | `from_import` | app | external |
| `docagent.llm.providers` | `from_import` | AnthropicProvider, GeminiProvider, OllamaProvider, OpenAIProvider | external |
| `git` | `from_import` | Repo | external |
| `httpx` | `import` | httpx | external |
| `openapi_spec_validator` | `from_import` | validate | external |
| `pathlib` | `from_import` | Path | external |
| `pytest` | `import` | pytest | external |
| `shutil` | `import` | shutil | external |
| `typer.testing` | `from_import` | CliRunner | external |
| `typing` | `from_import` | Any | external |
| `yaml` | `import` | yaml | external |





## Symboles



### `FIXTURES_DIR` (`constant`)

```python
FIXTURES_DIR
```

- **Visibilité** : `public`

- **Source** : `tests/test_e2e_cli.py#L24-L24`

Symbole `FIXTURES_DIR` (constant).


> Signature : `FIXTURES_DIR`






---

### `_copy_fixture` (`function`)

```python
def _copy_fixture(name: str, dest: Path) -> Path
```

- **Visibilité** : `protected`
- **Retour** : `Path`
- **Source** : `tests/test_e2e_cli.py#L28-L32`

Symbole `_copy_fixture` (function).


> Signature : `def _copy_fixture(name: str, dest: Path) -> Path`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `name` | `str` | ✅ | `—` | Paramètre `name` (str). |
| `dest` | `Path` | ✅ | `—` | Paramètre `dest` (Path). |





---

### `test_e2e_fastapi_fixture_generate_check_diff_and_db` (`function`)

```python
def test_e2e_fastapi_fixture_generate_check_diff_and_db(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_e2e_cli.py#L35-L88`

Criterion 1 & 4: generate produces valid OpenAPI 3.1; check returns 1 on removed param.


> Signature : `def test_e2e_fastapi_fixture_generate_check_diff_and_db(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_e2e_express_typescript_fixture` (`function`)

```python
def test_e2e_express_typescript_fixture(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_e2e_cli.py#L91-L109`

E2E generation on the Express TypeScript fixture extracts routes, DTOs, and Mermaid.


> Signature : `def test_e2e_express_typescript_fixture(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_e2e_incremental_mode_only_calls_llm_for_changed_module` (`function`)

```python
def test_e2e_incremental_mode_only_calls_llm_for_changed_module(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_e2e_cli.py#L112-L140`

Criterion 3: Modifying one function then running --incremental calls LLM only for that module.


> Signature : `def test_e2e_incremental_mode_only_calls_llm_for_changed_module(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_cli_init_and_dry_run` (`function`)

```python
def test_cli_init_and_dry_run(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_e2e_cli.py#L143-L151`

docagent init creates commented docagent.yaml and respects --dry-run.


> Signature : `def test_cli_init_and_dry_run(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

### `test_http_providers_with_mock_transport` (`function`)

```python
def test_http_providers_with_mock_transport(monkeypatch: pytest.MonkeyPatch) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_e2e_cli.py#L154-L240`

Verify Gemini, OpenAI, Anthropic, and Ollama HTTP request/response parsing.


> Signature : `def test_http_providers_with_mock_transport(monkeypatch: pytest.MonkeyPatch) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `monkeypatch` | `pytest.MonkeyPatch` | ✅ | `—` | Paramètre `monkeypatch` (pytest.MonkeyPatch). |





---

### `test_portal_server_sql_and_qa_apis` (`function`)

```python
def test_portal_server_sql_and_qa_apis(tmp_path: Path) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `tests/test_e2e_cli.py#L243-L290`

Portal API handlers expose live SQLite SQL explorer, dataset, check, and grounded LLM Q&A.


> Signature : `def test_portal_server_sql_and_qa_apis(tmp_path: Path) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `tmp_path` | `Path` | ✅ | `—` | Paramètre `tmp_path` (Path). |





---

