# DocAgent

> Plateforme complète de maintenance documentaire : **CLI autonome (`docagent/`)**, **base relationnelle SQLAlchemy 2.0 + Alembic (`backend/db/`)**, **API FastAPI + WebSockets (`backend/`)**, **interface React + Vite + TypeScript + Tailwind (`frontend/`)**, et **suite d'évaluation (`datasets/`)**.

---

## Présentation

<!-- docagent:start:presentation -->
**DocAgent** maintient automatiquement la documentation technique d'un dépôt logiciel multi-langage (Python, TypeScript/JavaScript, Go, Java) à chaque évolution du code, en mode complet ou incrémental via Git et cache SHA-256.

- **Principe central** : toutes les signatures, types, routes HTTP, schémas et dépendances sont extraits de manière déterministe dans une Représentation Intermédiaire (`ProjectIR` Pydantic v2). Le LLM rédige uniquement la prose explicative au format JSON strict validé par Pydantic (`temperature=0.0`), sans jamais inventer de paramètre, de type ou d'endpoint.
- **Base de données SQLAlchemy 2.0 + Alembic** : persistance complète (`projects`, `runs`, `documents` versionnés, `drift_issues`, `eval_results`) sur SQLite par défaut (ou toute URL `DOCAGENT_DATABASE_URL` PostgreSQL/SQLite).
- **Backend FastAPI + WebSocket** : orchestrateur asynchrone appelant `docagent` sans dupliquer sa logique, avec progression en direct sur `WS /jobs/{id}/stream` et clés API strictement côté serveur.
- **Frontend React + Vite + TypeScript + Tailwind** : 7 pages (Dashboard, Projets, Génération en direct, Documentation Markdown/OpenAPI/Mermaid/Diff, Écarts filtrables, Évaluation ROUGE-L, Paramètres FR/EN + mode sombre).
<!-- docagent:end:presentation -->

---

## Installation

<!-- docagent:start:installation -->
```bash
# 1. Backend & CLI (Python 3.11+)
python -m venv .venv
.venv\Scripts\Activate.ps1        # Linux/macOS : source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head

# 2. Frontend (Node 20+)
cd frontend
npm install
cd ..
```

Copiez `.env.example` vers `.env` et renseignez vos clés API côté serveur (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL`, `DOCAGENT_DATABASE_URL`).
<!-- docagent:end:installation -->

---

## Utilisation

<!-- docagent:start:utilisation -->
### Démarrage avec Docker Compose

```bash
docker compose up --build
# Frontend : http://localhost:5173
# Backend  : http://localhost:8000/docs
```

### Démarrage local (Backend + Frontend + CLI)

```bash
# Backend FastAPI (port 8000)
uvicorn backend.main:app --reload --port 8000

# Frontend Vite (port 5173)
cd frontend && npm run dev

# CLI DocAgent
docagent init
docagent generate --full --estimate
docagent generate --incremental
docagent check
docagent diff
```
<!-- docagent:end:utilisation -->

---

## Structure du projet

<!-- docagent:start:structure -->
```text
├── docagent/              # Moteur statique (scanner, analyzers, extractors/api, ir, llm, generators, drift, cache)
├── backend/               # FastAPI, schémas Pydantic, SQLAlchemy 2.0, Alembic, JobManager WS, évaluation
├── frontend/              # React + Vite + TypeScript + Tailwind + shadcn/ui + Vitest + Playwright
├── datasets/              # 3 projets benchmark (fastapi_orders, express_users, drifted_payments)
├── tests/                 # Tests unitaires & intégration Python (pytest + pytest-cov)
├── docker-compose.yml     # Orchestration backend + frontend
└── docagent.yaml          # Configuration DocAgent commentée
```
<!-- docagent:end:structure -->

---

## API & Contrats

<!-- docagent:start:api -->
Le backend FastAPI expose notamment :
- `POST /projects`, `GET /projects/{id}`, `PATCH /projects/{id}`, `DELETE /projects/{id}`
- `POST /projects/{id}/generate`, `GET /jobs/{id}`, `WS /jobs/{id}/stream`
- `GET /projects/{id}/docs/{path}`, `PUT /projects/{id}/docs/{path}`, `GET /projects/{id}/openapi`, `GET /projects/{id}/diff`
- `POST /projects/{id}/check`, `GET /projects/{id}/drift`
- `POST /eval/run`, `GET /eval/{id}`, `POST /estimate`, `GET /providers`, `GET /dashboard`
<!-- docagent:end:api -->

---

## Tests & Qualité

```bash
# Backend & CLI
ruff check docagent backend tests
mypy docagent backend
pytest

# Frontend (Vitest + Build + Playwright E2E)
cd frontend
npm test
npm run build
npx playwright test
```

---

## Contribution

<!-- docagent:start:contribution -->
1. Créez une branche dédiée.
2. Assurez la couverture de tests (`pytest`), le typage strict (`mypy --strict`), le lint (`ruff`) et les tests frontend (`npm test`).
3. Vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->

---

## Équipe & Répartition des tâches

| Membre | GitHub | Tâches & périmètre principal |
|---|---|---|
| **Ahmed Saad Ouabtar** | [`SN4XHH`](https://github.com/SN4XHH) | Architecture & IR (`docagent/ir`), analyseurs statiques (`ast` / `tree-sitter`), couche `LLMProvider` & prompts, cache SHA-256 / drift, base SQLAlchemy + Alembic et backend FastAPI (26 routes + WebSocket) |
| **Abdelahad Elktiymi** | [`Ahad44444444444444`](https://github.com/Ahad44444444444444) | Extracteurs d'API multi-frameworks (FastAPI, Flask, Express, NestJS, Spring) & OpenAPI 3.1, interface web React + TypeScript (7 pages), banc d'évaluation (`datasets/` 8 projets), tests et documentation |
