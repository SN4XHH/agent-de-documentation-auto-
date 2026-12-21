# DocAgent

> Plateforme complète de maintenance documentaire : **CLI autonome (`docagent/`)**, **base relationnelle SQLAlchemy 2.0 + Alembic (`backend/db/`)**, **API FastAPI + WebSockets (`backend/`)**, **interface React + Vite + TypeScript + Tailwind (`frontend/`)**, et **suite d'évaluation (`datasets/`)**.

---

## Présentation

<!-- docagent:start:presentation -->
**DocAgent** est un projet logiciel développé en javascript, python, typescript, documenté automatiquement par DocAgent.
<!-- docagent:end:presentation -->

---

## Installation

<!-- docagent:start:installation -->
Installez les dépendances du projet puis configurez les variables d'environnement requises (`.env`).
<!-- docagent:end:installation -->

---

## Utilisation

<!-- docagent:start:utilisation -->
Exécutez le point d'entrée principal du projet ou consultez la documentation API dans `docs/api/README.md`.
<!-- docagent:end:utilisation -->

---

## Structure du projet

<!-- docagent:start:structure -->
```text
DocAgent/
├── backend/__init__.py  (python, unknown)
├── backend/db/__init__.py  (python, data)
├── backend/db/migrations/env.py  (python, data)
├── backend/db/migrations/versions/0001_initial_schema.py  (python, data)
├── backend/db/models.py  (python, data)
├── backend/db/repositories.py  (python, data)
├── backend/db/session.py  (python, data)
├── backend/main.py  (python, unknown)
├── backend/schemas.py  (python, domain)
├── backend/services/__init__.py  (python, service)
├── backend/services/eval_service.py  (python, service)
├── backend/services/job_manager.py  (python, service)
├── docagent/__init__.py  (python, unknown)
├── docagent/analyzers/__init__.py  (python, unknown)
├── docagent/analyzers/base.py  (python, unknown)
├── docagent/analyzers/go_analyzer.py  (python, unknown)
├── docagent/analyzers/java_analyzer.py  (python, unknown)
├── docagent/analyzers/python_analyzer.py  (python, unknown)
├── docagent/analyzers/registry.py  (python, unknown)
├── docagent/analyzers/treesitter_utils.py  (python, util)
├── docagent/analyzers/ts_js_analyzer.py  (python, unknown)
├── docagent/cache/__init__.py  (python, data)
├── docagent/cache/database.py  (python, data)
├── docagent/cache/git_diff.py  (python, data)
├── docagent/cache/hash_cache.py  (python, data)
├── docagent/cli.py  (python, unknown)
├── docagent/config.py  (python, util)
├── docagent/drift/__init__.py  (python, unknown)
├── docagent/drift/detector.py  (python, unknown)
├── docagent/extractors/__init__.py  (python, unknown)
├── docagent/extractors/api/__init__.py  (python, api)
├── docagent/extractors/api/base.py  (python, api)
├── docagent/extractors/api/express_extractor.py  (python, api)
├── docagent/extractors/api/fastapi_extractor.py  (python, api)
├── docagent/extractors/api/flask_extractor.py  (python, api)
├── docagent/extractors/api/nestjs_extractor.py  (python, api)
├── docagent/extractors/api/registry.py  (python, api)
├── docagent/extractors/api/spring_extractor.py  (python, api)
├── docagent/generators/__init__.py  (python, unknown)
├── docagent/generators/architecture.py  (python, unknown)
├── docagent/generators/module_docs.py  (python, unknown)
├── docagent/generators/openapi.py  (python, unknown)
├── docagent/generators/portal.py  (python, unknown)
├── docagent/generators/readme.py  (python, unknown)
├── docagent/ir/__init__.py  (python, domain)
├── docagent/ir/models.py  (python, domain)
├── docagent/llm/__init__.py  (python, unknown)
├── docagent/llm/base.py  (python, unknown)
├── docagent/llm/dataset.py  (python, unknown)
├── docagent/llm/local_hf.py  (python, unknown)
├── docagent/llm/local_seq2seq.py  (python, unknown)
├── docagent/llm/prompt_loader.py  (python, unknown)
├── docagent/llm/providers.py  (python, unknown)
├── docagent/llm/schemas.py  (python, domain)
├── docagent/pipeline.py  (python, unknown)
├── docagent/scanner/__init__.py  (python, unknown)
├── docagent/scanner/scanner.py  (python, unknown)
├── docagent/templates/__init__.py  (python, unknown)
├── frontend/e2e/docagent.spec.ts  (typescript, unknown)
├── frontend/playwright.config.ts  (typescript, unknown)
├── frontend/postcss.config.js  (javascript, unknown)
├── frontend/src/App.test.tsx  (typescript, unknown)
├── frontend/src/App.tsx  (typescript, unknown)
├── frontend/src/components/CommandPalette.tsx  (typescript, unknown)
├── frontend/src/components/MermaidDiagram.tsx  (typescript, unknown)
├── frontend/src/components/ui/badge.tsx  (typescript, unknown)
├── frontend/src/components/ui/button.tsx  (typescript, unknown)
├── frontend/src/components/ui/card.tsx  (typescript, unknown)
├── frontend/src/components/ui/input.tsx  (typescript, unknown)
├── frontend/src/components/ui/progress.tsx  (typescript, unknown)
├── frontend/src/lib/api.ts  (typescript, api)
├── frontend/src/lib/i18n.ts  (typescript, util)
├── frontend/src/lib/utils.ts  (typescript, util)
├── frontend/src/main.tsx  (typescript, unknown)
├── frontend/src/pages/DashboardPage.tsx  (typescript, unknown)
├── frontend/src/pages/DocsPage.tsx  (typescript, unknown)
├── frontend/src/pages/DriftPage.tsx  (typescript, unknown)
├── frontend/src/pages/EvalPage.tsx  (typescript, unknown)
├── frontend/src/pages/GeneratePage.tsx  (typescript, unknown)
├── frontend/src/pages/ProjectsPage.tsx  (typescript, unknown)
├── frontend/src/pages/SettingsPage.tsx  (typescript, unknown)
├── frontend/src/test/setup.ts  (typescript, unknown)
├── frontend/src/vite-env.d.ts  (typescript, unknown)
├── frontend/tailwind.config.ts  (typescript, unknown)
├── frontend/vite.config.ts  (typescript, unknown)
├── frontend/vitest.config.ts  (typescript, unknown)
├── tests/__init__.py  (python, unknown)
├── tests/test_analyzers.py  (python, unknown)
├── tests/test_backend_api.py  (python, api)
├── tests/test_backend_db.py  (python, data)
├── tests/test_drift_and_cache.py  (python, data)
├── tests/test_e2e_cli.py  (python, unknown)
├── tests/test_evaluation.py  (python, unknown)
├── tests/test_extractors_openapi.py  (python, unknown)
├── tests/test_ir_config_scanner.py  (python, domain)
├── tests/test_llm_and_module_docs.py  (python, unknown)
├── tests/test_readme_architecture.py  (python, unknown)
├── tests/test_seq2seq.py  (python, unknown)
├── tests/test_training_lora.py  (python, unknown)
├── training/__init__.py  (python, unknown)
├── training/scripts/__init__.py  (python, unknown)
├── training/scripts/config_loader.py  (python, util)
├── training/scripts/download_dataset.py  (python, unknown)
├── training/scripts/evaluate_lora.py  (python, unknown)
├── training/scripts/evaluate_seq2seq.py  (python, unknown)
├── training/scripts/preprocess.py  (python, unknown)
├── training/scripts/seq2seq_model.py  (python, domain)
├── training/scripts/seq2seq_tokenizer.py  (python, unknown)
├── training/scripts/summarizer.py  (python, unknown)
├── training/scripts/train_lora.py  (python, unknown)
├── training/scripts/train_seq2seq.py  (python, unknown)
├── training/scripts/validate.py  (python, unknown)
```

- [`backend/__init__.py`](docs/modules/backend/__init__.md) — 0 symbole(s)
- [`backend/db/__init__.py`](docs/modules/backend/db/__init__.md) — 0 symbole(s)
- [`backend/db/migrations/env.py`](docs/modules/backend/db/migrations/env.md) — 2 symbole(s)
- [`backend/db/migrations/versions/0001_initial_schema.py`](docs/modules/backend/db/migrations/versions/0001_initial_schema.md) — 2 symbole(s)
- [`backend/db/models.py`](docs/modules/backend/db/models.md) — 8 symbole(s)
- [`backend/db/repositories.py`](docs/modules/backend/db/repositories.md) — 5 symbole(s)
- [`backend/db/session.py`](docs/modules/backend/db/session.md) — 7 symbole(s)
- [`backend/main.py`](docs/modules/backend/main.md) — 34 symbole(s)
- [`backend/schemas.py`](docs/modules/backend/schemas.md) — 22 symbole(s)
- [`backend/services/__init__.py`](docs/modules/backend/services/__init__.md) — 0 symbole(s)
- [`backend/services/eval_service.py`](docs/modules/backend/services/eval_service.md) — 3 symbole(s)
- [`backend/services/job_manager.py`](docs/modules/backend/services/job_manager.md) — 2 symbole(s)
- [`docagent/__init__.py`](docs/modules/docagent/__init__.md) — 0 symbole(s)
- [`docagent/analyzers/__init__.py`](docs/modules/docagent/analyzers/__init__.md) — 0 symbole(s)
- [`docagent/analyzers/base.py`](docs/modules/docagent/analyzers/base.md) — 3 symbole(s)
- [`docagent/analyzers/go_analyzer.py`](docs/modules/docagent/analyzers/go_analyzer.md) — 2 symbole(s)
- [`docagent/analyzers/java_analyzer.py`](docs/modules/docagent/analyzers/java_analyzer.md) — 3 symbole(s)
- [`docagent/analyzers/python_analyzer.py`](docs/modules/docagent/analyzers/python_analyzer.md) — 8 symbole(s)
- [`docagent/analyzers/registry.py`](docs/modules/docagent/analyzers/registry.md) — 1 symbole(s)
- [`docagent/analyzers/treesitter_utils.py`](docs/modules/docagent/analyzers/treesitter_utils.md) — 5 symbole(s)
- [`docagent/analyzers/ts_js_analyzer.py`](docs/modules/docagent/analyzers/ts_js_analyzer.md) — 1 symbole(s)
- [`docagent/cache/__init__.py`](docs/modules/docagent/cache/__init__.md) — 0 symbole(s)
- [`docagent/cache/database.py`](docs/modules/docagent/cache/database.md) — 3 symbole(s)
- [`docagent/cache/git_diff.py`](docs/modules/docagent/cache/git_diff.md) — 2 symbole(s)
- [`docagent/cache/hash_cache.py`](docs/modules/docagent/cache/hash_cache.md) — 1 symbole(s)
- [`docagent/cli.py`](docs/modules/docagent/cli.md) — 11 symbole(s)
- [`docagent/config.py`](docs/modules/docagent/config.md) — 9 symbole(s)
- [`docagent/drift/__init__.py`](docs/modules/docagent/drift/__init__.md) — 0 symbole(s)
- [`docagent/drift/detector.py`](docs/modules/docagent/drift/detector.md) — 10 symbole(s)
- [`docagent/extractors/__init__.py`](docs/modules/docagent/extractors/__init__.md) — 0 symbole(s)
- [`docagent/extractors/api/__init__.py`](docs/modules/docagent/extractors/api/__init__.md) — 0 symbole(s)
- [`docagent/extractors/api/base.py`](docs/modules/docagent/extractors/api/base.md) — 7 symbole(s)
- [`docagent/extractors/api/express_extractor.py`](docs/modules/docagent/extractors/api/express_extractor.md) — 5 symbole(s)
- [`docagent/extractors/api/fastapi_extractor.py`](docs/modules/docagent/extractors/api/fastapi_extractor.md) — 6 symbole(s)
- [`docagent/extractors/api/flask_extractor.py`](docs/modules/docagent/extractors/api/flask_extractor.md) — 4 symbole(s)
- [`docagent/extractors/api/nestjs_extractor.py`](docs/modules/docagent/extractors/api/nestjs_extractor.md) — 4 symbole(s)
- [`docagent/extractors/api/registry.py`](docs/modules/docagent/extractors/api/registry.md) — 1 symbole(s)
- [`docagent/extractors/api/spring_extractor.py`](docs/modules/docagent/extractors/api/spring_extractor.md) — 3 symbole(s)
- [`docagent/generators/__init__.py`](docs/modules/docagent/generators/__init__.md) — 0 symbole(s)
- [`docagent/generators/architecture.py`](docs/modules/docagent/generators/architecture.md) — 8 symbole(s)
- [`docagent/generators/module_docs.py`](docs/modules/docagent/generators/module_docs.md) — 7 symbole(s)
- [`docagent/generators/openapi.py`](docs/modules/docagent/generators/openapi.md) — 8 symbole(s)
- [`docagent/generators/portal.py`](docs/modules/docagent/generators/portal.md) — 5 symbole(s)
- [`docagent/generators/readme.py`](docs/modules/docagent/generators/readme.md) — 7 symbole(s)
- [`docagent/ir/__init__.py`](docs/modules/docagent/ir/__init__.md) — 0 symbole(s)
- [`docagent/ir/models.py`](docs/modules/docagent/ir/models.md) — 17 symbole(s)
- [`docagent/llm/__init__.py`](docs/modules/docagent/llm/__init__.md) — 0 symbole(s)
- [`docagent/llm/base.py`](docs/modules/docagent/llm/base.md) — 12 symbole(s)
- [`docagent/llm/dataset.py`](docs/modules/docagent/llm/dataset.md) — 4 symbole(s)
- [`docagent/llm/local_hf.py`](docs/modules/docagent/llm/local_hf.md) — 2 symbole(s)
- [`docagent/llm/local_seq2seq.py`](docs/modules/docagent/llm/local_seq2seq.md) — 2 symbole(s)
- [`docagent/llm/prompt_loader.py`](docs/modules/docagent/llm/prompt_loader.md) — 2 symbole(s)
- [`docagent/llm/providers.py`](docs/modules/docagent/llm/providers.md) — 8 symbole(s)
- [`docagent/llm/schemas.py`](docs/modules/docagent/llm/schemas.md) — 7 symbole(s)
- [`docagent/pipeline.py`](docs/modules/docagent/pipeline.md) — 7 symbole(s)
- [`docagent/scanner/__init__.py`](docs/modules/docagent/scanner/__init__.md) — 0 symbole(s)
- [`docagent/scanner/scanner.py`](docs/modules/docagent/scanner/scanner.md) — 5 symbole(s)
- [`docagent/templates/__init__.py`](docs/modules/docagent/templates/__init__.md) — 0 symbole(s)
- [`frontend/e2e/docagent.spec.ts`](docs/modules/frontend/e2e/docagent.spec.md) — 0 symbole(s)
- [`frontend/playwright.config.ts`](docs/modules/frontend/playwright.config.md) — 0 symbole(s)
- [`frontend/postcss.config.js`](docs/modules/frontend/postcss.config.md) — 0 symbole(s)
- [`frontend/src/App.test.tsx`](docs/modules/frontend/src/App.test.md) — 0 symbole(s)
- [`frontend/src/App.tsx`](docs/modules/frontend/src/App.md) — 2 symbole(s)
- [`frontend/src/components/CommandPalette.tsx`](docs/modules/frontend/src/components/CommandPalette.md) — 2 symbole(s)
- [`frontend/src/components/MermaidDiagram.tsx`](docs/modules/frontend/src/components/MermaidDiagram.md) — 1 symbole(s)
- [`frontend/src/components/ui/badge.tsx`](docs/modules/frontend/src/components/ui/badge.md) — 2 symbole(s)
- [`frontend/src/components/ui/button.tsx`](docs/modules/frontend/src/components/ui/button.md) — 1 symbole(s)
- [`frontend/src/components/ui/card.tsx`](docs/modules/frontend/src/components/ui/card.md) — 4 symbole(s)
- [`frontend/src/components/ui/input.tsx`](docs/modules/frontend/src/components/ui/input.md) — 0 symbole(s)
- [`frontend/src/components/ui/progress.tsx`](docs/modules/frontend/src/components/ui/progress.md) — 1 symbole(s)
- [`frontend/src/lib/api.ts`](docs/modules/frontend/src/lib/api.md) — 14 symbole(s)
- [`frontend/src/lib/i18n.ts`](docs/modules/frontend/src/lib/i18n.md) — 1 symbole(s)
- [`frontend/src/lib/utils.ts`](docs/modules/frontend/src/lib/utils.md) — 1 symbole(s)
- [`frontend/src/main.tsx`](docs/modules/frontend/src/main.md) — 0 symbole(s)
- [`frontend/src/pages/DashboardPage.tsx`](docs/modules/frontend/src/pages/DashboardPage.md) — 1 symbole(s)
- [`frontend/src/pages/DocsPage.tsx`](docs/modules/frontend/src/pages/DocsPage.md) — 2 symbole(s)
- [`frontend/src/pages/DriftPage.tsx`](docs/modules/frontend/src/pages/DriftPage.md) — 1 symbole(s)
- [`frontend/src/pages/EvalPage.tsx`](docs/modules/frontend/src/pages/EvalPage.md) — 1 symbole(s)
- [`frontend/src/pages/GeneratePage.tsx`](docs/modules/frontend/src/pages/GeneratePage.md) — 1 symbole(s)
- [`frontend/src/pages/ProjectsPage.tsx`](docs/modules/frontend/src/pages/ProjectsPage.md) — 2 symbole(s)
- [`frontend/src/pages/SettingsPage.tsx`](docs/modules/frontend/src/pages/SettingsPage.md) — 2 symbole(s)
- [`frontend/src/test/setup.ts`](docs/modules/frontend/src/test/setup.md) — 0 symbole(s)
- [`frontend/src/vite-env.d.ts`](docs/modules/frontend/src/vite-env.d.md) — 0 symbole(s)
- [`frontend/tailwind.config.ts`](docs/modules/frontend/tailwind.config.md) — 0 symbole(s)
- [`frontend/vite.config.ts`](docs/modules/frontend/vite.config.md) — 0 symbole(s)
- [`frontend/vitest.config.ts`](docs/modules/frontend/vitest.config.md) — 0 symbole(s)
- [`tests/__init__.py`](docs/modules/tests/__init__.md) — 0 symbole(s)
- [`tests/test_analyzers.py`](docs/modules/tests/test_analyzers.md) — 6 symbole(s)
- [`tests/test_backend_api.py`](docs/modules/tests/test_backend_api.md) — 3 symbole(s)
- [`tests/test_backend_db.py`](docs/modules/tests/test_backend_db.md) — 1 symbole(s)
- [`tests/test_drift_and_cache.py`](docs/modules/tests/test_drift_and_cache.md) — 3 symbole(s)
- [`tests/test_e2e_cli.py`](docs/modules/tests/test_e2e_cli.md) — 8 symbole(s)
- [`tests/test_evaluation.py`](docs/modules/tests/test_evaluation.md) — 2 symbole(s)
- [`tests/test_extractors_openapi.py`](docs/modules/tests/test_extractors_openapi.md) — 6 symbole(s)
- [`tests/test_ir_config_scanner.py`](docs/modules/tests/test_ir_config_scanner.md) — 3 symbole(s)
- [`tests/test_llm_and_module_docs.py`](docs/modules/tests/test_llm_and_module_docs.md) — 4 symbole(s)
- [`tests/test_readme_architecture.py`](docs/modules/tests/test_readme_architecture.md) — 4 symbole(s)
- [`tests/test_seq2seq.py`](docs/modules/tests/test_seq2seq.md) — 5 symbole(s)
- [`tests/test_training_lora.py`](docs/modules/tests/test_training_lora.md) — 6 symbole(s)
- [`training/__init__.py`](docs/modules/training/__init__.md) — 0 symbole(s)
- [`training/scripts/__init__.py`](docs/modules/training/scripts/__init__.md) — 0 symbole(s)
- [`training/scripts/config_loader.py`](docs/modules/training/scripts/config_loader.md) — 2 symbole(s)
- [`training/scripts/download_dataset.py`](docs/modules/training/scripts/download_dataset.md) — 3 symbole(s)
- [`training/scripts/evaluate_lora.py`](docs/modules/training/scripts/evaluate_lora.md) — 4 symbole(s)
- [`training/scripts/evaluate_seq2seq.py`](docs/modules/training/scripts/evaluate_seq2seq.md) — 3 symbole(s)
- [`training/scripts/preprocess.py`](docs/modules/training/scripts/preprocess.md) — 10 symbole(s)
- [`training/scripts/seq2seq_model.py`](docs/modules/training/scripts/seq2seq_model.md) — 3 symbole(s)
- [`training/scripts/seq2seq_tokenizer.py`](docs/modules/training/scripts/seq2seq_tokenizer.md) — 14 symbole(s)
- [`training/scripts/summarizer.py`](docs/modules/training/scripts/summarizer.md) — 6 symbole(s)
- [`training/scripts/train_lora.py`](docs/modules/training/scripts/train_lora.md) — 3 symbole(s)
- [`training/scripts/train_seq2seq.py`](docs/modules/training/scripts/train_seq2seq.md) — 6 symbole(s)
- [`training/scripts/validate.py`](docs/modules/training/scripts/validate.md) — 1 symbole(s)
<!-- docagent:end:structure -->

---

## API & Contrats

<!-- docagent:start:api -->
Spécification complète : [Documentation API](docs/api/README.md) · [OpenAPI 3.1](docs/api/openapi.yaml)

| Méthode | Chemin | Handler | Auth |
|---|---|---|---|
| `GET` | `/dashboard` | `get_dashboard` | — |
| `POST` | `/estimate` | `estimate_cost` | — |
| `GET` | `/eval` | `list_evals` | — |
| `POST` | `/eval/run` | `run_eval` | — |
| `GET` | `/eval/{eval_id}` | `get_eval` | — |
| `GET` | `/health` | `health` | — |
| `GET` | `/jobs/{job_id}` | `get_job` | — |
| `GET` | `/projects` | `list_projects` | — |
| `POST` | `/projects` | `create_project` | — |
| `DELETE` | `/projects/{project_id}` | `delete_project` | — |
| `GET` | `/projects/{project_id}` | `get_project` | — |
| `PATCH` | `/projects/{project_id}` | `update_project` | — |
| `POST` | `/projects/{project_id}/ask` | `ask_project_assistant` | — |
| `POST` | `/projects/{project_id}/check` | `check_project_drift` | — |
| `GET` | `/projects/{project_id}/diff` | `get_project_diff` | — |
| `GET` | `/projects/{project_id}/doc-versions/{doc_id}` | `get_project_doc_version` | — |
| `GET` | `/projects/{project_id}/docs` | `list_project_docs` | — |
| `GET` | `/projects/{project_id}/docs/{doc_path}` | `get_project_doc` | — |
| `PUT` | `/projects/{project_id}/docs/{doc_path}` | `update_project_doc` | — |
| `GET` | `/projects/{project_id}/drift` | `get_project_drift` | — |
| `POST` | `/projects/{project_id}/generate` | `start_generate` | — |
| `GET` | `/projects/{project_id}/health` | `get_project_health` | — |
| `GET` | `/projects/{project_id}/openapi` | `get_project_openapi` | — |
| `GET` | `/projects/{project_id}/runs` | `list_project_runs` | — |
| `GET` | `/providers` | `list_providers` | — |
| `POST` | `/training/evaluate` | `start_lora_evaluation` | — |
| `GET` | `/training/overview` | `get_training_overview` | — |
| `POST` | `/training/seq2seq/evaluate` | `start_seq2seq_evaluation` | — |
| `POST` | `/training/seq2seq/start` | `start_seq2seq_training` | — |
| `POST` | `/training/start` | `start_lora_training` | — |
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
Créez une branche, ajoutez des tests unitaires et vérifiez la cohérence documentaire avec `docagent check`.
<!-- docagent:end:contribution -->

---

## Équipe & Répartition des tâches

| Membre | GitHub | Tâches & périmètre principal |
|---|---|---|
| **Ahmed Saad Ouabtar** | [`SN4XHH`](https://github.com/SN4XHH) | Architecture & IR (`docagent/ir`), analyseurs statiques (`ast` / `tree-sitter`), couche `LLMProvider` & prompts, cache SHA-256 / drift, base SQLAlchemy + Alembic et backend FastAPI (26 routes + WebSocket) |
| **Abdelahad Elktiymi** | [`Ahad44444444444444`](https://github.com/Ahad44444444444444) | Extracteurs d'API multi-frameworks (FastAPI, Flask, Express, NestJS, Spring) & OpenAPI 3.1, interface web React + TypeScript (7 pages), banc d'évaluation (`datasets/` 8 projets), tests et documentation |
