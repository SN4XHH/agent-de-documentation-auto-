# docagent.llm.prompt_loader

> **Chemin** : `docagent/llm/prompt_loader.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 15

## Aperçu

Loader for versioned Markdown prompts stored in `docagent/llm/prompts/`.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `pathlib` | `from_import` | Path | external |





## Symboles



### `_PROMPTS_DIR` (`constant`)

```python
_PROMPTS_DIR
```

- **Visibilité** : `protected`

- **Source** : `docagent/llm/prompt_loader.py#L7-L7`

Symbole `_PROMPTS_DIR` (constant).


> Signature : `_PROMPTS_DIR`






---

### `load_prompt` (`function`)

```python
def load_prompt(name: str, version: str = 'v1') -> str
```

- **Visibilité** : `public`
- **Retour** : `str`
- **Source** : `docagent/llm/prompt_loader.py#L10-L15`

Load a versioned prompt markdown file by base name and version.


> Signature : `def load_prompt(name: str, version: str = 'v1') -> str`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `name` | `str` | ✅ | `—` | Paramètre `name` (str). |
| `version` | `str` | ❌ | `'v1'` | Paramètre `version` (str). |





---

