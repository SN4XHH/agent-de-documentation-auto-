# Architecture — DocAgent

Ce document présente l'architecture globale, la hiérarchie des dossiers, les flux de données (en ligne et hors ligne) ainsi que la séparation entre les **poids IA entraînés (`models/finetuned/`)** et les **modèles de données (`models.py`)** de **DocAgent**.

> **Note** : Le fichier [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) est généré automatiquement par la commande `docagent generate`. Ce fichier `ARCHITECTURE.md` à la racine couvre l'ensemble de la plateforme (moteur CLI, pipeline LoRA, backend FastAPI, base SQLAlchemy, frontend React et banc d'évaluation).

---

## 1. Principe fondateur

**Analyse statique d'abord, LLM ensuite** :

1. Tous les faits techniques (signatures, paramètres, types, schémas de données, dépendances d'importation, routes HTTP et codes d'erreur) sont extraits de façon **déterministe** dans une Représentation Intermédiaire typée (`ProjectIR`, Pydantic v2) sans jamais exécuter le code cible.
2. Les modèles de langage (notamment l'adaptateur LoRA local **`models/finetuned/`** ou les fournisseurs cloud/Ollama) ne rédigent que les **descriptions en langage naturel** à partir de cette vérité terrain.
3. Les écarts entre le code et la documentation existante (*drift*) sont détectés automatiquement et exploitables en CI/CD (`docagent check`, code sortie `1`).

---

## 2. Vue d'ensemble (Diagramme Mermaid)

```mermaid
flowchart TB
  subgraph OFFLINE["Flux hors ligne — Entraînement & Évaluation LoRA"]
    RAW["data/raw/<br/>CodeSearchNet-Python<br/>(455 243 fonctions)"]
    PREP["training/scripts/preprocess.py<br/>Retrait docstring AST + dédoublonnage"]
    PROC["data/processed/<br/>train / validation / test<br/>(436 352 fonctions)"]
    TRAIN["training/scripts/train_lora.py<br/>Qwen2.5-Coder-0.5B + LoRA r=8"]
    VAL["training/scripts/validate.py<br/>Promotion si loss améliorée"]
    MODEL["models/finetuned/<br/>adapter_model.safetensors<br/>model_card.json"]
    EVAL_LORA["training/scripts/evaluate_lora.py<br/>Base vs Affiné (ROUGE-L, BLEU-4)"]
    REP["reports/<br/>JSON / CSV métriques"]

    RAW --> PREP --> PROC --> TRAIN --> VAL --> MODEL
    PROC --> EVAL_LORA
    MODEL --> EVAL_LORA
    VAL --> REP
    EVAL_LORA --> REP
  end

  subgraph ONLINE["Flux en ligne — Application DocAgent"]
    UI["frontend/ (React + Vite, :5173)<br/>7 pages · Mermaid · Ctrl+K · FR/EN"]
    API["backend/ (FastAPI, :8000)<br/>29 routes (28 REST + 1 WebSocket)"]
    CLI["docagent/cli.py (Typer + Rich)<br/>7 commandes"]
    DBP["docagent_platform.db<br/>SQLAlchemy 2.0 + Alembic (5 tables)"]

    subgraph CORE["Moteur cœur — docagent/"]
      SCAN["scanner/scanner.py<br/>.gitignore / .docagentignore + SHA-256"]
      ANA["analyzers/<br/>Python (ast) · TS/JS, Go, Java (tree-sitter)"]
      EXT["extractors/api/<br/>FastAPI, Flask, Express, NestJS, Spring"]
      IR["ir/models.py<br/>ProjectIR (Pydantic v2)"]
      CACHE["cache/<br/>HashCache SHA-256 · GitPython · docagent.db"]
      LLM["llm/<br/>LLMProvider · prompts v1 · local_hf.py"]
      GEN["generators/<br/>Modules MD · OpenAPI 3.1 · README · Mermaid"]
      DRIFT["drift/detector.py<br/>9 catégories · drift-report.json"]
    end

    UI <--> API
    API <--> DBP
    API --> CORE
    CLI --> CORE
    SCAN --> ANA --> EXT --> IR
    IR --> CACHE
    IR --> LLM
    IR --> GEN
    IR --> DRIFT
    LLM --> GEN
    MODEL -. "chargé par local_hf.py<br/>(provider: finetuned)" .-> LLM
  end
```

---

## 3. Hiérarchie complète du dépôt

```text
agent de documentation/
├── docagent/                         # Moteur cœur (package Python)
│   ├── cli.py                        # CLI Typer/Rich (init, generate, check, diff, db, dataset, ui)
│   ├── config.py                     # Chargement et validation Pydantic de docagent.yaml
│   ├── pipeline.py                   # Orchestration scanner → analyseurs → IR → cache → LLM → docs → drift
│   ├── scanner/
│   │   └── scanner.py                # Parcours du dépôt (.gitignore, .docagentignore, SHA-256)
│   ├── analyzers/                    # Analyse statique multi-langage → ModuleIR
│   │   ├── registry.py               # Dispatch par langage
│   │   ├── python_analyzer.py        # AST natif + repli tree-sitter
│   │   ├── ts_js_analyzer.py         # TypeScript & JavaScript (tree-sitter)
│   │   ├── go_analyzer.py            # Go (tree-sitter)
│   │   └── java_analyzer.py          # Java (tree-sitter)
│   ├── extractors/api/               # Extraction déterministe des routes HTTP → EndpointIR
│   │   ├── registry.py
│   │   ├── fastapi_extractor.py
│   │   ├── flask_extractor.py
│   │   ├── express_extractor.py
│   │   ├── nestjs_extractor.py
│   │   └── spring_extractor.py
│   ├── ir/
│   │   └── models.py                 # [DONNÉES] Modèles Pydantic IR (pas des poids IA)
│   ├── llm/
│   │   ├── base.py                   # LLMProvider abstrait, RateLimiter, retry JSON Pydantic, coût
│   │   ├── providers.py              # Gemini, OpenAI, Anthropic, Ollama, FinetunedHFProvider, Mock
│   │   ├── local_hf.py               # Chargement lazy du modèle Qwen2.5-Coder + adaptateur LoRA
│   │   ├── dataset.py                # Export docs/.docagent/dataset.jsonl
│   │   ├── schemas.py                # Schémas JSON validés (ModuleDocDraft, QAAnswerDraft, ...)
│   │   └── prompts/                  # 5 prompts versionnés (module_doc, api_enrich, architecture, readme, qa)
│   ├── generators/
│   │   ├── module_docs.py            # Fiches Markdown par module
│   │   ├── openapi.py                # OpenAPI 3.1 validé + docs/api/README.md
│   │   ├── readme.py                 # Mise à jour non destructive entre balises docagent:start/end
│   │   ├── architecture.py           # docs/ARCHITECTURE.md + diagrammes Mermaid
│   │   └── portal.py                 # Portail HTML autonome (docs/index.html)
│   ├── drift/
│   │   └── detector.py               # Détection des 9 catégories d'écarts code ↔ doc
│   ├── cache/
│   │   ├── database.py               # Base SQLite locale embarquée (docs/.docagent/docagent.db)
│   │   ├── hash_cache.py             # Cache SHA-256 + manifeste cache.json
│   │   └── git_diff.py               # Diff Git incrémental (GitPython)
│   └── templates/                    # Templates Jinja2
│
├── training/                         # Pipeline d'entraînement et d'évaluation LoRA
│   ├── config.yaml                   # Hyperparamètres (dataset, modèle, prompt, LoRA, éval)
│   ├── scripts/
│   │   ├── config_loader.py          # Lecteur YAML de training/config.yaml
│   │   ├── download_dataset.py       # Téléchargement HuggingFace + manifeste Parquet
│   │   ├── preprocess.py             # Retrait docstring AST/regex + dédoublonnage sans fuite
│   │   ├── summarizer.py             # Formatage prompt + masquage -100 + clean_generation
│   │   ├── train_lora.py             # Affinage LoRA PEFT + courbe de perte
│   │   ├── validate.py               # Porte de validation avant promotion
│   │   └── evaluate_lora.py          # Comparaison Base vs Affiné (ROUGE-L, BLEU-4)
│   ├── checkpoints/                  # Checkpoints des runs (ex. run_20261218T152819/)
│   └── logs/
│       └── status.json               # Progression temps réel du dernier run LoRA
│
├── data/                             # Dataset CodeSearchNet-Python (hors Git)
│   ├── raw/                          # 4 fichiers Parquet bruts
│   └── processed/                    # Splits train / validation / test nettoyés (85,15 MB)
│
├── models/                           # Poids IA entraînés (hors Git)
│   └── finetuned/                    # Adaptateur LoRA promu + model_card.json
│
├── reports/                          # Preuves chiffrées JSON/CSV du pipeline LoRA
│   ├── dataset_statistics.json
│   ├── training_summary.json
│   ├── lora_evaluation.json
│   └── lora_predictions.csv
│
├── backend/                          # Backend Web FastAPI (port 8000)
│   ├── main.py                       # 29 routes (28 REST + 1 WebSocket)
│   ├── schemas.py                    # Schémas Pydantic v2 de l'API
│   ├── db/
│   │   ├── models.py                 # [DONNÉES] Tables SQLAlchemy 2.0 (pas des poids IA)
│   │   ├── repositories.py           # Repositories typés
│   │   ├── session.py                # Moteur SQLite / PostgreSQL (DOCAGENT_DATABASE_URL)
│   │   └── migrations/               # Migrations Alembic (0001_initial_schema.py)
│   ├── services/
│   │   ├── job_manager.py            # Jobs asynchrones + événements WebSocket
│   │   └── eval_service.py           # Benchmark multi-langage + ROUGE-L LCS
│   └── Dockerfile
│
├── frontend/                         # Interface Web React + Vite + TypeScript (port 5173)
│   ├── src/
│   │   ├── App.tsx                   # Navigation latérale, sélecteur global, Ctrl+K, FR/EN
│   │   ├── lib/api.ts                # Client REST & WebSocket typé
│   │   ├── components/               # CommandPalette, MermaidDiagram, UI shadcn
│   │   └── pages/                    # Dashboard, Projects, Generate, Docs, Drift, Eval, Settings
│   ├── e2e/docagent.spec.ts          # Test Playwright E2E
│   └── Dockerfile
│
├── datasets/                         # Banc d'évaluation système (8 projets multi-langages)
│   ├── fastapi_orders/               # Python / FastAPI
│   ├── flask_inventory/              # Python / Flask
│   ├── express_users/                # TypeScript / Express
│   ├── js_webhooks/                  # JavaScript / Express
│   ├── nestjs_catalog/               # TypeScript / NestJS
│   ├── spring_invoices/              # Java / Spring
│   ├── go_notifications/             # Go
│   └── drifted_payments/             # Python / FastAPI (dérive intentionnelle)
│
├── docs/                             # Documentation générée du projet DocAgent lui-même
│   ├── ARCHITECTURE.md               # Généré par docagent generate
│   ├── api/                          # openapi.yaml & README.md
│   ├── modules/                      # Fiches Markdown générées
│   ├── index.html                    # Portail HTML autonome
│   └── .docagent/                    # docagent.db, dataset.jsonl (52 ex.), drift-report.json
│
├── examples/output/                  # Démos générées (fastapi_shop, express_tasks)
├── tests/                            # 37 tests pytest + fixtures/
├── images/                           # Captures d'écran (page1.png → page7.png)
├── rapport_docagent.tex              # Rapport technique LaTeX
├── rapport_docagent.html             # Version HTML imprimable du rapport
├── docker-compose.yml                # Orchestration backend + frontend
└── .github/workflows/docagent.yml    # CI GitHub Actions (docagent check / --incremental)
```

> **Distinction importante** : les **vrais poids IA entraînés** se trouvent uniquement dans `models/finetuned/` (et l'archive dans `training/checkpoints/`). Les fichiers `docagent/ir/models.py`, `backend/db/models.py` et `datasets/.../models.py` sont des **modèles de données** (Pydantic / SQLAlchemy), pas des modèles de machine learning.

---

## 4. Flux d'exécution d'une génération temps réel

```mermaid
sequenceDiagram
  actor Dev as Développeur
  participant UI as Frontend React (:5173)
  participant API as Backend FastAPI (:8000)
  participant JM as JobManager
  participant PIPE as docagent.pipeline
  participant DB as SQLAlchemy DB

  Dev->>UI: Clique "Lancer la génération"
  UI->>API: POST /projects/{id}/generate
  API->>DB: Crée une ligne dans runs (pending)
  API->>JM: Lance le job asynchrone
  API-->>UI: 202 Accepted (run_id)
  UI->>API: WS /jobs/{id}/stream
  JM->>PIPE: scan → analyze → extract API → cache SHA-256 → LLM → generate → drift
  PIPE-->>JM: Progression (0% → 100%)
  JM-->>UI: Événements temps réel (status, progress, tokens)
  JM->>DB: Sauvegarde documents versionnés + drift_issues + fin du run
  UI-->>Dev: Documentation, diagrammes Mermaid & écarts mis à jour
```

---

## 5. Double persistance & schéma relationnel

DocAgent sépare deux bases SQLite (la base plateforme accepte PostgreSQL via `DOCAGENT_DATABASE_URL`) :

1. **Base locale du moteur CLI (`docs/.docagent/docagent.db`)** : autonome dans chaque dépôt cible (`projects`, `modules`, `symbols`, `endpoints`, `schemas`, `dependencies`, `llm_cache`, `generation_runs`, `drift_runs`).
2. **Base plateforme Web (`docagent_platform.db`, SQLAlchemy 2.0 + Alembic)** :

```mermaid
erDiagram
  projects ||--o{ runs : "possède"
  projects ||--o{ documents : "versionne"
  projects ||--o{ drift_issues : "détecte"
  projects ||--o{ eval_results : "mesure"
  runs ||--o{ drift_issues : "génère"

  projects {
    string id PK
    string name
    string root_path UK
    string language
    string provider
    string model
  }
  runs {
    string id PK
    string project_id FK
    string mode
    string status
    int progress
    int modules_processed
    int cache_hits
    int llm_calls
    int tokens_used
  }
  documents {
    string id PK
    string project_id FK
    string path
    string doc_type
    int version
    string sha256
  }
  drift_issues {
    string id PK
    string project_id FK
    string run_id FK
    string severity
    string category
    string target
    bool resolved
  }
  eval_results {
    string id PK
    string project_id FK
    float endpoint_precision
    float endpoint_recall
    float endpoint_f1
    float drift_detection_accuracy
    float rouge_l
  }
```

---

## 6. Couche LLM & Pipeline d'affinage LoRA

### Fournisseurs `LLMProvider` (`docagent/llm/providers.py`)

| Provider | Modèle par défaut | Rôle |
|---|---|---|
| `finetuned` | `qwen2.5-coder-0.5b-lora` | Adaptateur LoRA local entraîné et promu (`models/finetuned/`) |
| `gemini` | `gemini-2.5-flash` | API cloud Google (défaut CLI, `GEMINI_API_KEY`) |
| `openai` | `gpt-4o-mini` | API cloud OpenAI (`OPENAI_API_KEY`) |
| `anthropic` | `claude-3-5-sonnet-latest` | API cloud Anthropic (`ANTHROPIC_API_KEY`) |
| `ollama` | `llama3.1` | Modèle local via Ollama (`OLLAMA_BASE_URL`) |
| `mock` | `mock-deterministic` | Fournisseur déterministe hors-ligne (tests & CI) |

### Résultats vérifiés de l'entraînement LoRA (`run_20261218T152819`)

- **Dataset (`reports/dataset_statistics.json`)** : `CodeSearchNet-Python` (`455 243` brutes → `436 352` retenues : `393 267` train / `21 898` validation / `21 187` test, `85,15 MB`).
- **Entraînement (`reports/training_summary.json`)** : `Qwen/Qwen2.5-Coder-0.5B-Instruct` (`495 114 112` paramètres), LoRA `r=8` (`1 081 344` paramètres entraînables, `0,22 %`), `32` exemples train / `16` val sur CPU, masquage `-100` des tokens du prompt.
- **Perte de validation** : `3.4175` (base) → **`3.2899`** (affiné) → **promu** dans `models/finetuned/`.
- **Évaluation (`reports/lora_evaluation.json`, `16` fonctions de test inédites)** :
  - Base : ROUGE-L = `0.1858` · BLEU-4 = `0.0969`
  - Affiné LoRA : ROUGE-L = **`0.2048`** · BLEU-4 = **`0.1081`**

---

## 7. API Backend (29 routes) & Qualité logicielle

- **Projets & Plateforme** : `/health`, `/providers`, `/dashboard`, CRUD `/projects` & `/projects/{id}`.
- **Génération & Jobs** : `POST /projects/{id}/generate`, `GET /projects/{id}/runs`, `GET /jobs/{id}`, `WS /jobs/{id}/stream`.
- **Documentation & Versioning** : `GET /projects/{id}/docs`, `GET/PUT /projects/{id}/docs/{path}`, `GET /projects/{id}/doc-versions/{doc_id}`, `GET /projects/{id}/openapi`, `GET /projects/{id}/diff`.
- **Drift, Santé & Assistant** : `POST /projects/{id}/check`, `GET /projects/{id}/drift`, `GET /projects/{id}/health`, `POST /projects/{id}/ask`.
- **Évaluation & LoRA** : `POST /estimate`, `POST /eval/run`, `GET /eval`, `GET /eval/{eval_id}`, `GET /training/overview`, `POST /training/start`, `POST /training/evaluate`.

**Dernières vérifications automatisées** :
- `ruff check docagent backend training tests` → `All checks passed!`
- `mypy docagent backend` (`strict`) → `Success: no issues found in 57 source files`
- `pytest` (`--cov=docagent --cov=backend`) → **`37 passed`**, couverture globale **`85 %`**
- `frontend` `npm test -- --run` (Vitest) → **`1 passed`** · `tsc -b && vite build` → réussi
