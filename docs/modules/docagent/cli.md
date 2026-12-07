# docagent.cli

> **Chemin** : `docagent/cli.py` · **Langage** : `python` · **Couche** : `unknown` · **LOC** : 370

## Aperçu

Typer CLI entrypoint with Rich terminal interface for DocAgent.


**Concepts clés** : layer:unknown · language:python



## Dépendances

| Cible | Type | Symboles | Portée |
|---|---|---|---|
| `__future__` | `from_import` | annotations | external |
| `dataclasses` | `from_import` | dataclass | external |
| `difflib` | `import` | difflib | external |
| `docagent.cache.database` | `from_import` | DocAgentDatabase | external |
| `docagent.config` | `from_import` | DEFAULT_CONFIG_FILENAME, DocAgentConfig, LanguageCode, ProviderName, load_config, render_default_config_yaml | external |
| `docagent.drift.detector` | `from_import` | DriftReport | external |
| `docagent.generators.portal` | `from_import` | create_portal_server | external |
| `docagent.pipeline` | `from_import` | run_check, run_diff, run_generate | external |
| `dotenv` | `from_import` | load_dotenv | external |
| `json` | `import` | json | external |
| `pathlib` | `from_import` | Path | external |
| `rich.console` | `from_import` | Console | external |
| `rich.panel` | `from_import` | Panel | external |
| `rich.syntax` | `from_import` | Syntax | external |
| `rich.table` | `from_import` | Table | external |
| `typer` | `import` | typer | external |
| `typing` | `from_import` | Annotated | external |
| `webbrowser` | `import` | webbrowser | external |




## Schémas & Modèles


### `CLIState` (`dataclass`)


Global CLI overrides shared across subcommands.



| Champ | Type | Requis | Défaut |
|---|---|---|---|
| `dry_run` | `bool` | ❌ | `False` |
| `verbose` | `bool` | ❌ | `False` |
| `provider` | `ProviderName | None` | ❌ | `None` |
| `model` | `str | None` | ❌ | `None` |
| `lang` | `LanguageCode | None` | ❌ | `None` |
| `root` | `Path` | ❌ | `Path('.')` |





## Symboles



### `CLIState` (`class`)

```python
class CLIState
```

- **Visibilité** : `public`

- **Source** : `docagent/cli.py#L44-L52`

Global CLI overrides shared across subcommands.


> Signature : `class CLIState`





#### `CLIState.dry_run` (`property`)

```python
dry_run: bool = False
```

- **Retour** : `bool`
Membre `CLIState.dry_run`.



#### `CLIState.verbose` (`property`)

```python
verbose: bool = False
```

- **Retour** : `bool`
Membre `CLIState.verbose`.



#### `CLIState.provider` (`property`)

```python
provider: ProviderName | None = None
```

- **Retour** : `ProviderName | None`
Membre `CLIState.provider`.



#### `CLIState.model` (`property`)

```python
model: str | None = None
```

- **Retour** : `str | None`
Membre `CLIState.model`.



#### `CLIState.lang` (`property`)

```python
lang: LanguageCode | None = None
```

- **Retour** : `LanguageCode | None`
Membre `CLIState.lang`.



#### `CLIState.root` (`property`)

```python
root: Path = Path('.')
```

- **Retour** : `Path`
Membre `CLIState.root`.




---

### `_load_effective_config` (`function`)

```python
def _load_effective_config(state: CLIState, provider: ProviderName | None = None, model: str | None = None, lang: LanguageCode | None = None) -> DocAgentConfig
```

- **Visibilité** : `protected`
- **Retour** : `DocAgentConfig`
- **Source** : `docagent/cli.py#L55-L72`

Load `docagent.yaml` and apply global or command-level CLI overrides.


> Signature : `def _load_effective_config(state: CLIState, provider: ProviderName | None = None, model: str | None = None, lang: LanguageCode | None = None) -> DocAgentConfig`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `state` | `CLIState` | ✅ | `—` | Paramètre `state` (CLIState). |
| `provider` | `ProviderName | None` | ❌ | `None` | Paramètre `provider` (ProviderName | None). |
| `model` | `str | None` | ❌ | `None` | Paramètre `model` (str | None). |
| `lang` | `LanguageCode | None` | ❌ | `None` | Paramètre `lang` (LanguageCode | None). |





---

### `_render_drift_table` (`function`)

```python
def _render_drift_table(report: DriftReport) -> None
```

- **Visibilité** : `protected`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L75-L106`

Render a colored Rich summary table of drift issues.


> Signature : `def _render_drift_table(report: DriftReport) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `report` | `DriftReport` | ✅ | `—` | Paramètre `report` (DriftReport). |





---

### `main` (`function`)

```python
def main(ctx: typer.Context, dry_run: Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')] = False, verbose: Annotated[bool, typer.Option('--verbose', '-v', help="Afficher les détails d'exécution.")] = False, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM (gemini, openai, anthropic, ollama, mock).')] = None, model: Annotated[str | None, typer.Option('--model', help='Nom du modèle LLM à utiliser.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue de génération (fr|en).')] = None, root: Annotated[Path, typer.Option('--root', help='Répertoire racine du projet cible.')] = Path('.')) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L110-L129`

Configure les options globales de DocAgent.


> Signature : `def main(ctx: typer.Context, dry_run: Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')] = False, verbose: Annotated[bool, typer.Option('--verbose', '-v', help="Afficher les détails d'exécution.")] = False, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM (gemini, openai, anthropic, ollama, mock).')] = None, model: Annotated[str | None, typer.Option('--model', help='Nom du modèle LLM à utiliser.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue de génération (fr|en).')] = None, root: Annotated[Path, typer.Option('--root', help='Répertoire racine du projet cible.')] = Path('.')) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `dry_run` | `Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')]` | ❌ | `False` | Paramètre `dry_run` (Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')]). |
| `verbose` | `Annotated[bool, typer.Option('--verbose', '-v', help="Afficher les détails d'exécution.")]` | ❌ | `False` | Paramètre `verbose` (Annotated[bool, typer.Option('--verbose', '-v', help="Afficher les détails d'exécution.")]). |
| `provider` | `Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM (gemini, openai, anthropic, ollama, mock).')]` | ❌ | `None` | Paramètre `provider` (Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM (gemini, openai, anthropic, ollama, mock).')]). |
| `model` | `Annotated[str | None, typer.Option('--model', help='Nom du modèle LLM à utiliser.')]` | ❌ | `None` | Paramètre `model` (Annotated[str | None, typer.Option('--model', help='Nom du modèle LLM à utiliser.')]). |
| `lang` | `Annotated[LanguageCode | None, typer.Option('--lang', help='Langue de génération (fr|en).')]` | ❌ | `None` | Paramètre `lang` (Annotated[LanguageCode | None, typer.Option('--lang', help='Langue de génération (fr|en).')]). |
| `root` | `Annotated[Path, typer.Option('--root', help='Répertoire racine du projet cible.')]` | ❌ | `Path('.')` | Paramètre `root` (Annotated[Path, typer.Option('--root', help='Répertoire racine du projet cible.')]). |





---

### `init` (`function`)

```python
def init(ctx: typer.Context, force: Annotated[bool, typer.Option('--force', help='Écraser un docagent.yaml existant.')] = False) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L133-L150`

Génère `docagent.yaml` avec des valeurs par défaut commentées.


> Signature : `def init(ctx: typer.Context, force: Annotated[bool, typer.Option('--force', help='Écraser un docagent.yaml existant.')] = False) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `force` | `Annotated[bool, typer.Option('--force', help='Écraser un docagent.yaml existant.')]` | ❌ | `False` | Paramètre `force` (Annotated[bool, typer.Option('--force', help='Écraser un docagent.yaml existant.')]). |





---

### `generate` (`function`)

```python
def generate(ctx: typer.Context, full: Annotated[bool, typer.Option('--full', help='Régénération complète.')] = False, incremental: Annotated[bool, typer.Option('--incremental', help='Seulement les fichiers modifiés depuis le dernier commit documenté.')] = False, estimate: Annotated[bool, typer.Option('--estimate', help="Afficher l'estimation de coût/tokens avant exécution.")] = False, dry_run: Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')] = False, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')] = None, model: Annotated[str | None, typer.Option('--model', help='Modèle LLM.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')] = None) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L154-L222`

Analyse le code et génère/met à jour toute la documentation.


> Signature : `def generate(ctx: typer.Context, full: Annotated[bool, typer.Option('--full', help='Régénération complète.')] = False, incremental: Annotated[bool, typer.Option('--incremental', help='Seulement les fichiers modifiés depuis le dernier commit documenté.')] = False, estimate: Annotated[bool, typer.Option('--estimate', help="Afficher l'estimation de coût/tokens avant exécution.")] = False, dry_run: Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')] = False, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')] = None, model: Annotated[str | None, typer.Option('--model', help='Modèle LLM.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')] = None) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `full` | `Annotated[bool, typer.Option('--full', help='Régénération complète.')]` | ❌ | `False` | Paramètre `full` (Annotated[bool, typer.Option('--full', help='Régénération complète.')]). |
| `incremental` | `Annotated[bool, typer.Option('--incremental', help='Seulement les fichiers modifiés depuis le dernier commit documenté.')]` | ❌ | `False` | Paramètre `incremental` (Annotated[bool, typer.Option('--incremental', help='Seulement les fichiers modifiés depuis le dernier commit documenté.')]). |
| `estimate` | `Annotated[bool, typer.Option('--estimate', help="Afficher l'estimation de coût/tokens avant exécution.")]` | ❌ | `False` | Paramètre `estimate` (Annotated[bool, typer.Option('--estimate', help="Afficher l'estimation de coût/tokens avant exécution.")]). |
| `dry_run` | `Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')]` | ❌ | `False` | Paramètre `dry_run` (Annotated[bool, typer.Option('--dry-run', help='Simuler sans écrire sur disque.')]). |
| `provider` | `Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')]` | ❌ | `None` | Paramètre `provider` (Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')]). |
| `model` | `Annotated[str | None, typer.Option('--model', help='Modèle LLM.')]` | ❌ | `None` | Paramètre `model` (Annotated[str | None, typer.Option('--model', help='Modèle LLM.')]). |
| `lang` | `Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')]` | ❌ | `None` | Paramètre `lang` (Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')]). |





---

### `check` (`function`)

```python
def check(ctx: typer.Context, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')] = None) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L226-L240`

Détecte les écarts code ↔ documentation sans rien écrire (exit 1 si écart critique).


> Signature : `def check(ctx: typer.Context, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')] = None) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `provider` | `Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')]` | ❌ | `None` | Paramètre `provider` (Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')]). |
| `lang` | `Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')]` | ❌ | `None` | Paramètre `lang` (Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')]). |





---

### `diff` (`function`)

```python
def diff(ctx: typer.Context, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')] = None, model: Annotated[str | None, typer.Option('--model', help='Modèle LLM.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')] = None) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L244-L269`

Affiche les changements de documentation proposés avant de les écrire.


> Signature : `def diff(ctx: typer.Context, provider: Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')] = None, model: Annotated[str | None, typer.Option('--model', help='Modèle LLM.')] = None, lang: Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')] = None) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `provider` | `Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')]` | ❌ | `None` | Paramètre `provider` (Annotated[ProviderName | None, typer.Option('--provider', help='Fournisseur LLM.')]). |
| `model` | `Annotated[str | None, typer.Option('--model', help='Modèle LLM.')]` | ❌ | `None` | Paramètre `model` (Annotated[str | None, typer.Option('--model', help='Modèle LLM.')]). |
| `lang` | `Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')]` | ❌ | `None` | Paramètre `lang` (Annotated[LanguageCode | None, typer.Option('--lang', help='Langue (fr|en).')]). |





---

### `db` (`function`)

```python
def db(ctx: typer.Context, preview: Annotated[bool, typer.Option('--preview', help='Afficher un aperçu des lignes de chaque table.')] = False) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L273-L304`

Affiche les statistiques de la base SQLite et l'historique des exécutions.


> Signature : `def db(ctx: typer.Context, preview: Annotated[bool, typer.Option('--preview', help='Afficher un aperçu des lignes de chaque table.')] = False) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `preview` | `Annotated[bool, typer.Option('--preview', help='Afficher un aperçu des lignes de chaque table.')]` | ❌ | `False` | Paramètre `preview` (Annotated[bool, typer.Option('--preview', help='Afficher un aperçu des lignes de chaque table.')]). |





---

### `dataset` (`function`)

```python
def dataset(ctx: typer.Context) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L308-L332`

Affiche un aperçu du dataset JSONL (IR -> JSON structuré) généré pour l'entraînement/éval LLM.


> Signature : `def dataset(ctx: typer.Context) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |





---

### `ui` (`function`)

```python
def ui(ctx: typer.Context, port: Annotated[int, typer.Option('--port', help='Port HTTP local.')] = 8765, no_browser: Annotated[bool, typer.Option('--no-browser', help='Ne pas ouvrir automatiquement le navigateur.')] = False) -> None
```

- **Visibilité** : `public`
- **Retour** : `None`
- **Source** : `docagent/cli.py#L336-L366`

Lance le portail Web interactif de documentation (`docs/index.html`).


> Signature : `def ui(ctx: typer.Context, port: Annotated[int, typer.Option('--port', help='Port HTTP local.')] = 8765, no_browser: Annotated[bool, typer.Option('--no-browser', help='Ne pas ouvrir automatiquement le navigateur.')] = False) -> None`



| Paramètre | Type | Requis | Défaut | Description |
|---|---|---|---|---|
| `ctx` | `typer.Context` | ✅ | `—` | Paramètre `ctx` (typer.Context). |
| `port` | `Annotated[int, typer.Option('--port', help='Port HTTP local.')]` | ❌ | `8765` | Paramètre `port` (Annotated[int, typer.Option('--port', help='Port HTTP local.')]). |
| `no_browser` | `Annotated[bool, typer.Option('--no-browser', help='Ne pas ouvrir automatiquement le navigateur.')]` | ❌ | `False` | Paramètre `no_browser` (Annotated[bool, typer.Option('--no-browser', help='Ne pas ouvrir automatiquement le navigateur.')]). |





---

