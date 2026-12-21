# Architecture — DocAgent

DocAgent est structuré autour de 112 module(s) répartis en 6 couche(s) et expose 30 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 10 | `docagent/extractors/api/__init__.py`, `docagent/extractors/api/base.py`, `docagent/extractors/api/express_extractor.py`, `docagent/extractors/api/fastapi_extractor.py`, `docagent/extractors/api/flask_extractor.py`, `docagent/extractors/api/nestjs_extractor.py`, `docagent/extractors/api/registry.py`, `docagent/extractors/api/spring_extractor.py` | Contient 10 module(s) dédiés à la couche `api`. |
| `data` | 12 | `backend/db/__init__.py`, `backend/db/migrations/env.py`, `backend/db/migrations/versions/0001_initial_schema.py`, `backend/db/models.py`, `backend/db/repositories.py`, `backend/db/session.py`, `docagent/cache/__init__.py`, `docagent/cache/database.py` | Contient 12 module(s) dédiés à la couche `data`. |
| `domain` | 6 | `backend/schemas.py`, `docagent/ir/__init__.py`, `docagent/ir/models.py`, `docagent/llm/schemas.py`, `tests/test_ir_config_scanner.py`, `training/scripts/seq2seq_model.py` | Contient 6 module(s) dédiés à la couche `domain`. |
| `service` | 3 | `backend/services/__init__.py`, `backend/services/eval_service.py`, `backend/services/job_manager.py` | Contient 3 module(s) dédiés à la couche `service`. |
| `unknown` | 76 | `backend/__init__.py`, `backend/main.py`, `docagent/__init__.py`, `docagent/analyzers/__init__.py`, `docagent/analyzers/base.py`, `docagent/analyzers/go_analyzer.py`, `docagent/analyzers/java_analyzer.py`, `docagent/analyzers/python_analyzer.py` | Contient 76 module(s) dédiés à la couche `unknown`. |
| `util` | 5 | `docagent/analyzers/treesitter_utils.py`, `docagent/config.py`, `frontend/src/lib/i18n.ts`, `frontend/src/lib/utils.ts`, `training/scripts/config_loader.py` | Contient 5 module(s) dédiés à la couche `util`. |


## Vue des composants

```mermaid
flowchart TD
  subgraph layer_api["Layer: api"]
    docagent_extractors_api___init___py["docagent/extractors/api/__init__.py"]
    docagent_extractors_api_base_py["docagent/extractors/api/base.py"]
    docagent_extractors_api_express_extractor_py["docagent/extractors/api/express_extractor.py"]
    docagent_extractors_api_fastapi_extractor_py["docagent/extractors/api/fastapi_extractor.py"]
    docagent_extractors_api_flask_extractor_py["docagent/extractors/api/flask_extractor.py"]
    docagent_extractors_api_nestjs_extractor_py["docagent/extractors/api/nestjs_extractor.py"]
    docagent_extractors_api_registry_py["docagent/extractors/api/registry.py"]
    docagent_extractors_api_spring_extractor_py["docagent/extractors/api/spring_extractor.py"]
    frontend_src_lib_api_ts["frontend/src/lib/api.ts"]
    tests_test_backend_api_py["tests/test_backend_api.py"]
  end
  subgraph layer_data["Layer: data"]
    backend_db___init___py["backend/db/__init__.py"]
    backend_db_migrations_env_py["backend/db/migrations/env.py"]
    backend_db_migrations_versions_0001_initial_schema_py["backend/db/migrations/versions/0001_initial_schema.py"]
    backend_db_models_py["backend/db/models.py"]
    backend_db_repositories_py["backend/db/repositories.py"]
    backend_db_session_py["backend/db/session.py"]
    docagent_cache___init___py["docagent/cache/__init__.py"]
    docagent_cache_database_py["docagent/cache/database.py"]
    docagent_cache_git_diff_py["docagent/cache/git_diff.py"]
    docagent_cache_hash_cache_py["docagent/cache/hash_cache.py"]
    tests_test_backend_db_py["tests/test_backend_db.py"]
    tests_test_drift_and_cache_py["tests/test_drift_and_cache.py"]
  end
  subgraph layer_domain["Layer: domain"]
    backend_schemas_py["backend/schemas.py"]
    docagent_ir___init___py["docagent/ir/__init__.py"]
    docagent_ir_models_py["docagent/ir/models.py"]
    docagent_llm_schemas_py["docagent/llm/schemas.py"]
    tests_test_ir_config_scanner_py["tests/test_ir_config_scanner.py"]
    training_scripts_seq2seq_model_py["training/scripts/seq2seq_model.py"]
  end
  subgraph layer_service["Layer: service"]
    backend_services___init___py["backend/services/__init__.py"]
    backend_services_eval_service_py["backend/services/eval_service.py"]
    backend_services_job_manager_py["backend/services/job_manager.py"]
  end
  subgraph layer_unknown["Layer: unknown"]
    backend___init___py["backend/__init__.py"]
    backend_main_py["backend/main.py"]
    docagent___init___py["docagent/__init__.py"]
    docagent_analyzers___init___py["docagent/analyzers/__init__.py"]
    docagent_analyzers_base_py["docagent/analyzers/base.py"]
    docagent_analyzers_go_analyzer_py["docagent/analyzers/go_analyzer.py"]
    docagent_analyzers_java_analyzer_py["docagent/analyzers/java_analyzer.py"]
    docagent_analyzers_python_analyzer_py["docagent/analyzers/python_analyzer.py"]
    docagent_analyzers_registry_py["docagent/analyzers/registry.py"]
    docagent_analyzers_ts_js_analyzer_py["docagent/analyzers/ts_js_analyzer.py"]
    docagent_cli_py["docagent/cli.py"]
    docagent_drift___init___py["docagent/drift/__init__.py"]
    docagent_drift_detector_py["docagent/drift/detector.py"]
    docagent_extractors___init___py["docagent/extractors/__init__.py"]
    docagent_generators___init___py["docagent/generators/__init__.py"]
    docagent_generators_architecture_py["docagent/generators/architecture.py"]
    docagent_generators_module_docs_py["docagent/generators/module_docs.py"]
    docagent_generators_openapi_py["docagent/generators/openapi.py"]
    docagent_generators_portal_py["docagent/generators/portal.py"]
    docagent_generators_readme_py["docagent/generators/readme.py"]
    docagent_llm___init___py["docagent/llm/__init__.py"]
    docagent_llm_base_py["docagent/llm/base.py"]
    docagent_llm_dataset_py["docagent/llm/dataset.py"]
    docagent_llm_local_hf_py["docagent/llm/local_hf.py"]
    docagent_llm_local_seq2seq_py["docagent/llm/local_seq2seq.py"]
    docagent_llm_prompt_loader_py["docagent/llm/prompt_loader.py"]
    docagent_llm_providers_py["docagent/llm/providers.py"]
    docagent_pipeline_py["docagent/pipeline.py"]
    docagent_scanner___init___py["docagent/scanner/__init__.py"]
    docagent_scanner_scanner_py["docagent/scanner/scanner.py"]
    docagent_templates___init___py["docagent/templates/__init__.py"]
    frontend_e2e_docagent_spec_ts["frontend/e2e/docagent.spec.ts"]
    frontend_playwright_config_ts["frontend/playwright.config.ts"]
    frontend_postcss_config_js["frontend/postcss.config.js"]
    frontend_src_App_test_tsx["frontend/src/App.test.tsx"]
    frontend_src_App_tsx["frontend/src/App.tsx"]
    frontend_src_components_CommandPalette_tsx["frontend/src/components/CommandPalette.tsx"]
    frontend_src_components_MermaidDiagram_tsx["frontend/src/components/MermaidDiagram.tsx"]
    frontend_src_components_ui_badge_tsx["frontend/src/components/ui/badge.tsx"]
    frontend_src_components_ui_button_tsx["frontend/src/components/ui/button.tsx"]
    frontend_src_components_ui_card_tsx["frontend/src/components/ui/card.tsx"]
    frontend_src_components_ui_input_tsx["frontend/src/components/ui/input.tsx"]
    frontend_src_components_ui_progress_tsx["frontend/src/components/ui/progress.tsx"]
    frontend_src_main_tsx["frontend/src/main.tsx"]
    frontend_src_pages_DashboardPage_tsx["frontend/src/pages/DashboardPage.tsx"]
    frontend_src_pages_DocsPage_tsx["frontend/src/pages/DocsPage.tsx"]
    frontend_src_pages_DriftPage_tsx["frontend/src/pages/DriftPage.tsx"]
    frontend_src_pages_EvalPage_tsx["frontend/src/pages/EvalPage.tsx"]
    frontend_src_pages_GeneratePage_tsx["frontend/src/pages/GeneratePage.tsx"]
    frontend_src_pages_ProjectsPage_tsx["frontend/src/pages/ProjectsPage.tsx"]
    frontend_src_pages_SettingsPage_tsx["frontend/src/pages/SettingsPage.tsx"]
    frontend_src_test_setup_ts["frontend/src/test/setup.ts"]
    frontend_src_vite_env_d_ts["frontend/src/vite-env.d.ts"]
    frontend_tailwind_config_ts["frontend/tailwind.config.ts"]
    frontend_vite_config_ts["frontend/vite.config.ts"]
    frontend_vitest_config_ts["frontend/vitest.config.ts"]
    tests___init___py["tests/__init__.py"]
    tests_test_analyzers_py["tests/test_analyzers.py"]
    tests_test_e2e_cli_py["tests/test_e2e_cli.py"]
    tests_test_evaluation_py["tests/test_evaluation.py"]
    tests_test_extractors_openapi_py["tests/test_extractors_openapi.py"]
    tests_test_llm_and_module_docs_py["tests/test_llm_and_module_docs.py"]
    tests_test_readme_architecture_py["tests/test_readme_architecture.py"]
    tests_test_seq2seq_py["tests/test_seq2seq.py"]
    tests_test_training_lora_py["tests/test_training_lora.py"]
    training___init___py["training/__init__.py"]
    training_scripts___init___py["training/scripts/__init__.py"]
    training_scripts_download_dataset_py["training/scripts/download_dataset.py"]
    training_scripts_evaluate_lora_py["training/scripts/evaluate_lora.py"]
    training_scripts_evaluate_seq2seq_py["training/scripts/evaluate_seq2seq.py"]
    training_scripts_preprocess_py["training/scripts/preprocess.py"]
    training_scripts_seq2seq_tokenizer_py["training/scripts/seq2seq_tokenizer.py"]
    training_scripts_summarizer_py["training/scripts/summarizer.py"]
    training_scripts_train_lora_py["training/scripts/train_lora.py"]
    training_scripts_train_seq2seq_py["training/scripts/train_seq2seq.py"]
    training_scripts_validate_py["training/scripts/validate.py"]
  end
  subgraph layer_util["Layer: util"]
    docagent_analyzers_treesitter_utils_py["docagent/analyzers/treesitter_utils.py"]
    docagent_config_py["docagent/config.py"]
    frontend_src_lib_i18n_ts["frontend/src/lib/i18n.ts"]
    frontend_src_lib_utils_ts["frontend/src/lib/utils.ts"]
    training_scripts_config_loader_py["training/scripts/config_loader.py"]
  end
  backend_db___init___py --> backend_db_models_py
  backend_db___init___py --> backend_db_repositories_py
  backend_db___init___py --> backend_db_session_py
  backend_db_migrations_env_py --> backend_db_models_py
  backend_db_migrations_env_py --> backend_db_session_py
  backend_db_repositories_py --> backend_db_models_py
  backend_main_py --> backend_db_models_py
  backend_main_py --> backend_db_repositories_py
  backend_main_py --> backend_db_session_py
  backend_main_py --> backend_schemas_py
  backend_main_py --> backend_services_eval_service_py
  backend_main_py --> backend_services_job_manager_py
  backend_main_py --> docagent_cache_database_py
  backend_main_py --> docagent_config_py
  backend_main_py --> docagent_llm_base_py
  backend_main_py --> docagent_llm_local_hf_py
  backend_main_py --> docagent_llm_local_seq2seq_py
  backend_main_py --> docagent_llm_prompt_loader_py
  backend_main_py --> docagent_llm_providers_py
  backend_main_py --> docagent_llm_schemas_py
  backend_main_py --> docagent_pipeline_py
  backend_services_eval_service_py --> docagent_config_py
  backend_services_eval_service_py --> docagent_drift_detector_py
  backend_services_eval_service_py --> docagent_generators_module_docs_py
  backend_services_eval_service_py --> docagent_llm_providers_py
  backend_services_eval_service_py --> docagent_pipeline_py
  backend_services_job_manager_py --> backend_db_repositories_py
  backend_services_job_manager_py --> backend_db_session_py
  backend_services_job_manager_py --> docagent_config_py
  backend_services_job_manager_py --> docagent_pipeline_py
  docagent_analyzers___init___py --> docagent_analyzers_base_py
  docagent_analyzers___init___py --> docagent_analyzers_go_analyzer_py
  docagent_analyzers___init___py --> docagent_analyzers_java_analyzer_py
  docagent_analyzers___init___py --> docagent_analyzers_python_analyzer_py
  docagent_analyzers___init___py --> docagent_analyzers_registry_py
  docagent_analyzers___init___py --> docagent_analyzers_ts_js_analyzer_py
  docagent_analyzers_base_py --> docagent_ir_models_py
  docagent_analyzers_base_py --> docagent_scanner_scanner_py
  docagent_analyzers_go_analyzer_py --> docagent_analyzers_base_py
  docagent_analyzers_go_analyzer_py --> docagent_analyzers_treesitter_utils_py
  docagent_analyzers_go_analyzer_py --> docagent_ir_models_py
  docagent_analyzers_go_analyzer_py --> docagent_scanner_scanner_py
  docagent_analyzers_java_analyzer_py --> docagent_analyzers_base_py
  docagent_analyzers_java_analyzer_py --> docagent_analyzers_treesitter_utils_py
  docagent_analyzers_java_analyzer_py --> docagent_ir_models_py
  docagent_analyzers_java_analyzer_py --> docagent_scanner_scanner_py
  docagent_analyzers_python_analyzer_py --> docagent_analyzers_base_py
  docagent_analyzers_python_analyzer_py --> docagent_analyzers_treesitter_utils_py
  docagent_analyzers_python_analyzer_py --> docagent_ir_models_py
  docagent_analyzers_python_analyzer_py --> docagent_scanner_scanner_py
  docagent_analyzers_registry_py --> docagent_analyzers_base_py
  docagent_analyzers_registry_py --> docagent_analyzers_go_analyzer_py
  docagent_analyzers_registry_py --> docagent_analyzers_java_analyzer_py
  docagent_analyzers_registry_py --> docagent_analyzers_python_analyzer_py
  docagent_analyzers_registry_py --> docagent_analyzers_ts_js_analyzer_py
  docagent_analyzers_registry_py --> docagent_ir_models_py
  docagent_analyzers_registry_py --> docagent_scanner_scanner_py
  docagent_analyzers_ts_js_analyzer_py --> docagent_analyzers_base_py
  docagent_analyzers_ts_js_analyzer_py --> docagent_analyzers_treesitter_utils_py
  docagent_analyzers_ts_js_analyzer_py --> docagent_ir_models_py
  docagent_analyzers_ts_js_analyzer_py --> docagent_scanner_scanner_py
  docagent_cache___init___py --> docagent_cache_database_py
  docagent_cache___init___py --> docagent_cache_git_diff_py
  docagent_cache___init___py --> docagent_cache_hash_cache_py
  docagent_cache_database_py --> docagent_ir_models_py
  docagent_cache_database_py --> docagent_llm_schemas_py
  docagent_cache_hash_cache_py --> docagent_cache_database_py
  docagent_cache_hash_cache_py --> docagent_ir_models_py
  docagent_cache_hash_cache_py --> docagent_llm_schemas_py
  docagent_cache_hash_cache_py --> docagent_scanner_scanner_py
  docagent_cli_py --> docagent_cache_database_py
  docagent_cli_py --> docagent_config_py
  docagent_cli_py --> docagent_drift_detector_py
  docagent_cli_py --> docagent_generators_portal_py
  docagent_cli_py --> docagent_pipeline_py
  docagent_drift___init___py --> docagent_drift_detector_py
  docagent_drift_detector_py --> docagent_config_py
  docagent_drift_detector_py --> docagent_generators_module_docs_py
  docagent_drift_detector_py --> docagent_ir_models_py
  docagent_extractors_api___init___py --> docagent_extractors_api_base_py
  docagent_extractors_api___init___py --> docagent_extractors_api_express_extractor_py
  docagent_extractors_api___init___py --> docagent_extractors_api_fastapi_extractor_py
  docagent_extractors_api___init___py --> docagent_extractors_api_flask_extractor_py
  docagent_extractors_api___init___py --> docagent_extractors_api_nestjs_extractor_py
  docagent_extractors_api___init___py --> docagent_extractors_api_registry_py
  docagent_extractors_api___init___py --> docagent_extractors_api_spring_extractor_py
  docagent_extractors_api_base_py --> docagent_ir_models_py
  docagent_extractors_api_express_extractor_py --> docagent_extractors_api_base_py
  docagent_extractors_api_express_extractor_py --> docagent_ir_models_py
  docagent_extractors_api_fastapi_extractor_py --> docagent_extractors_api_base_py
  docagent_extractors_api_fastapi_extractor_py --> docagent_ir_models_py
  docagent_extractors_api_flask_extractor_py --> docagent_extractors_api_base_py
  docagent_extractors_api_flask_extractor_py --> docagent_ir_models_py
  docagent_extractors_api_nestjs_extractor_py --> docagent_extractors_api_base_py
  docagent_extractors_api_nestjs_extractor_py --> docagent_ir_models_py
  docagent_extractors_api_registry_py --> docagent_extractors_api_base_py
  docagent_extractors_api_registry_py --> docagent_extractors_api_express_extractor_py
  docagent_extractors_api_registry_py --> docagent_extractors_api_fastapi_extractor_py
  docagent_extractors_api_registry_py --> docagent_extractors_api_flask_extractor_py
  docagent_extractors_api_registry_py --> docagent_extractors_api_nestjs_extractor_py
  docagent_extractors_api_registry_py --> docagent_extractors_api_spring_extractor_py
  docagent_extractors_api_registry_py --> docagent_ir_models_py
  docagent_extractors_api_spring_extractor_py --> docagent_extractors_api_base_py
  docagent_extractors_api_spring_extractor_py --> docagent_ir_models_py
  docagent_generators_architecture_py --> docagent_ir_models_py
  docagent_generators_architecture_py --> docagent_llm_base_py
  docagent_generators_architecture_py --> docagent_llm_prompt_loader_py
  docagent_generators_architecture_py --> docagent_llm_schemas_py
  docagent_generators_module_docs_py --> docagent_ir_models_py
  docagent_generators_module_docs_py --> docagent_llm_base_py
  docagent_generators_module_docs_py --> docagent_llm_prompt_loader_py
  docagent_generators_module_docs_py --> docagent_llm_schemas_py
  docagent_generators_openapi_py --> docagent_ir_models_py
  docagent_generators_portal_py --> docagent_cache_database_py
  docagent_generators_portal_py --> docagent_config_py
  docagent_generators_portal_py --> docagent_drift_detector_py
  docagent_generators_portal_py --> docagent_generators_architecture_py
  docagent_generators_portal_py --> docagent_ir_models_py
  docagent_generators_portal_py --> docagent_llm_base_py
  docagent_generators_portal_py --> docagent_llm_dataset_py
  docagent_generators_portal_py --> docagent_llm_prompt_loader_py
  docagent_generators_portal_py --> docagent_llm_providers_py
  docagent_generators_portal_py --> docagent_llm_schemas_py
  docagent_generators_readme_py --> docagent_generators_module_docs_py
  docagent_generators_readme_py --> docagent_ir_models_py
  docagent_generators_readme_py --> docagent_llm_base_py
  docagent_generators_readme_py --> docagent_llm_prompt_loader_py
  docagent_generators_readme_py --> docagent_llm_schemas_py
  docagent_ir___init___py --> docagent_ir_models_py
  docagent_llm___init___py --> docagent_llm_base_py
  docagent_llm___init___py --> docagent_llm_providers_py
  docagent_llm_base_py --> docagent_ir_models_py
  docagent_llm_dataset_py --> docagent_cache_database_py
  docagent_llm_dataset_py --> docagent_ir_models_py
  docagent_llm_dataset_py --> docagent_llm_prompt_loader_py
  docagent_llm_local_hf_py --> training_scripts_config_loader_py
  docagent_llm_local_hf_py --> training_scripts_preprocess_py
  docagent_llm_local_hf_py --> training_scripts_summarizer_py
  docagent_llm_local_seq2seq_py --> training_scripts_preprocess_py
  docagent_llm_providers_py --> docagent_llm_base_py
  docagent_pipeline_py --> docagent_analyzers_registry_py
  docagent_pipeline_py --> docagent_cache_database_py
  docagent_pipeline_py --> docagent_cache_git_diff_py
  docagent_pipeline_py --> docagent_cache_hash_cache_py
  docagent_pipeline_py --> docagent_config_py
  docagent_pipeline_py --> docagent_drift_detector_py
  docagent_pipeline_py --> docagent_extractors_api_registry_py
  docagent_pipeline_py --> docagent_generators_architecture_py
  docagent_pipeline_py --> docagent_generators_module_docs_py
  docagent_pipeline_py --> docagent_generators_openapi_py
  docagent_pipeline_py --> docagent_generators_portal_py
  docagent_pipeline_py --> docagent_generators_readme_py
  docagent_pipeline_py --> docagent_ir_models_py
  docagent_pipeline_py --> docagent_llm_base_py
  docagent_pipeline_py --> docagent_llm_dataset_py
  docagent_pipeline_py --> docagent_llm_prompt_loader_py
  docagent_pipeline_py --> docagent_llm_providers_py
  docagent_pipeline_py --> docagent_llm_schemas_py
  docagent_pipeline_py --> docagent_scanner_scanner_py
  docagent_scanner___init___py --> docagent_scanner_scanner_py
  docagent_scanner_scanner_py --> docagent_config_py
  docagent_scanner_scanner_py --> docagent_ir_models_py
  tests_test_analyzers_py --> docagent_analyzers_registry_py
  tests_test_analyzers_py --> docagent_ir_models_py
  tests_test_analyzers_py --> docagent_scanner_scanner_py
  tests_test_backend_api_py --> backend_db_models_py
  tests_test_backend_api_py --> backend_db_session_py
  tests_test_backend_api_py --> backend_main_py
  tests_test_backend_db_py --> backend_db_repositories_py
  tests_test_backend_db_py --> backend_db_session_py
  tests_test_drift_and_cache_py --> docagent_analyzers_registry_py
  tests_test_drift_and_cache_py --> docagent_cache_database_py
  tests_test_drift_and_cache_py --> docagent_cache_git_diff_py
  tests_test_drift_and_cache_py --> docagent_cache_hash_cache_py
  tests_test_drift_and_cache_py --> docagent_drift_detector_py
  tests_test_drift_and_cache_py --> docagent_generators_module_docs_py
  tests_test_drift_and_cache_py --> docagent_generators_openapi_py
  tests_test_drift_and_cache_py --> docagent_ir_models_py
  tests_test_drift_and_cache_py --> docagent_llm_providers_py
  tests_test_drift_and_cache_py --> docagent_scanner_scanner_py
  tests_test_e2e_cli_py --> docagent_cli_py
  tests_test_e2e_cli_py --> docagent_llm_providers_py
  tests_test_evaluation_py --> backend_services_eval_service_py
  tests_test_extractors_openapi_py --> docagent_analyzers_registry_py
  tests_test_extractors_openapi_py --> docagent_extractors_api_registry_py
  tests_test_extractors_openapi_py --> docagent_generators_openapi_py
  tests_test_extractors_openapi_py --> docagent_ir_models_py
  tests_test_extractors_openapi_py --> docagent_scanner_scanner_py
  tests_test_ir_config_scanner_py --> docagent_config_py
  tests_test_ir_config_scanner_py --> docagent_ir_models_py
  tests_test_ir_config_scanner_py --> docagent_scanner_scanner_py
  tests_test_llm_and_module_docs_py --> docagent_analyzers_registry_py
  tests_test_llm_and_module_docs_py --> docagent_generators_module_docs_py
  tests_test_llm_and_module_docs_py --> docagent_ir_models_py
  tests_test_llm_and_module_docs_py --> docagent_llm_base_py
  tests_test_llm_and_module_docs_py --> docagent_llm_providers_py
  tests_test_llm_and_module_docs_py --> docagent_llm_schemas_py
  tests_test_llm_and_module_docs_py --> docagent_scanner_scanner_py
  tests_test_readme_architecture_py --> docagent_analyzers_registry_py
  tests_test_readme_architecture_py --> docagent_generators_architecture_py
  tests_test_readme_architecture_py --> docagent_generators_readme_py
  tests_test_readme_architecture_py --> docagent_ir_models_py
  tests_test_readme_architecture_py --> docagent_llm_providers_py
  tests_test_readme_architecture_py --> docagent_scanner_scanner_py
  tests_test_seq2seq_py --> backend_main_py
  tests_test_seq2seq_py --> docagent_llm_providers_py
  tests_test_seq2seq_py --> training_scripts_seq2seq_model_py
  tests_test_seq2seq_py --> training_scripts_seq2seq_tokenizer_py
  tests_test_training_lora_py --> backend_db_models_py
  tests_test_training_lora_py --> backend_db_session_py
  tests_test_training_lora_py --> backend_main_py
  tests_test_training_lora_py --> docagent_llm_providers_py
  tests_test_training_lora_py --> training_scripts_config_loader_py
  tests_test_training_lora_py --> training_scripts_preprocess_py
  tests_test_training_lora_py --> training_scripts_summarizer_py
  tests_test_training_lora_py --> training_scripts_validate_py
  training_scripts_download_dataset_py --> training_scripts_config_loader_py
  training_scripts_evaluate_lora_py --> backend_services_eval_service_py
  training_scripts_evaluate_lora_py --> training_scripts_config_loader_py
  training_scripts_evaluate_lora_py --> training_scripts_summarizer_py
  training_scripts_evaluate_seq2seq_py --> backend_services_eval_service_py
  training_scripts_evaluate_seq2seq_py --> training_scripts_config_loader_py
  training_scripts_evaluate_seq2seq_py --> training_scripts_evaluate_lora_py
  training_scripts_evaluate_seq2seq_py --> training_scripts_seq2seq_model_py
  training_scripts_evaluate_seq2seq_py --> training_scripts_seq2seq_tokenizer_py
  training_scripts_preprocess_py --> training_scripts_config_loader_py
  training_scripts_seq2seq_model_py --> training_scripts_seq2seq_tokenizer_py
  training_scripts_train_lora_py --> training_scripts_config_loader_py
  training_scripts_train_lora_py --> training_scripts_summarizer_py
  training_scripts_train_lora_py --> training_scripts_validate_py
  training_scripts_train_seq2seq_py --> training_scripts_config_loader_py
  training_scripts_train_seq2seq_py --> training_scripts_seq2seq_model_py
  training_scripts_train_seq2seq_py --> training_scripts_seq2seq_tokenizer_py
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  participant Service as Service Layer
  participant Data as Data / Domain Layer
  Client->>API: GET /dashboard
  API->>Service: Validate & dispatch
  Service->>Data: Load / persist entities
  Data-->>Service: Domain model / result
  Service-->>API: DTO / response payload
  API-->>Client: HTTP 200 / JSON
```

Les requêtes HTTP entrent par la couche API, délèguent le traitement métier à la couche Service et s'appuient sur les schémas de domaine et la couche Données.


## Modèles & Schémas de données

```mermaid
erDiagram
  ApiEndpointEnrichment {
    str endpoint_id
    str summary
    str description
  }
  ApiEnrichDraft {
    list_ApiEndpointEnrichment_ endpoints
  }
  ApiEnrichDraft ||--o{ ApiEndpointEnrichment : "endpoints"
  ArchitectureDraft {
    str executive_summary
    dict_str__str_ layer_responsibilities
    str request_flow_explanation
    list_str_ conventions_and_decisions
  }
  AskRequest {
    str question
    ProviderLiteral___None provider
    str___None model
    Literal__fr____en_____None lang
  }
  AskResponse {
    string answer
    string__ cited_modules
    string__ cited_symbols
    string confidence
    string provider
    string model
    number tokens
  }
  BadgeProps {
    _default_____success_____warning_____error_____info_____outline_ variant
  }
  Base {
  }
  BaseAPIExtractor {
    FrameworkKind framework
  }
  BaseAPIExtractor ||--o{ FrameworkKind : "framework"
  BaseAnalyzer {
    Language language
  }
  BaseAnalyzer ||--o{ Language : "language"
  ButtonProps {
    _default_____secondary_____destructive_____outline_____ghost_ variant
    _default_____sm_ size
  }
  CLIState {
    bool dry_run
    bool verbose
    ProviderName___None provider
    str___None model
    LanguageCode___None lang
    Path root
  }
  CommandPaletteProps {
    boolean open
    ______void onClose
    Array___key__string__label__string___ pages
    Project__ projects
    _key__string_____void onSelectPage
    _id__string_____void onSelectProject
  }
  CostEstimate {
    str provider
    str model
    int modules_count
    int batches
    int estimated_input_tokens
    int estimated_output_tokens
    float estimated_cost_usd
  }
  DashboardStats {
    number projects_count
    number runs_count
    number documents_count
    number open_drift_errors
    number health_score
    EvalResult___null latest_eval
    Job__ recent_runs
  }
  DashboardStatsOut {
    int projects_count
    int runs_count
    int documents_count
    int open_drift_errors
    int health_score
    EvalResultOut___None latest_eval
    list_JobOut_ recent_runs
  }
  DashboardStatsOut ||--o{ EvalResultOut : "latest_eval"
  DashboardStatsOut ||--o{ JobOut : "recent_runs"
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
