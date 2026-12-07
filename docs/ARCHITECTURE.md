# Architecture — DocAgent

DocAgent est structuré autour de 52 module(s) répartis en 5 couche(s) et expose 0 endpoint(s) HTTP.

## Couches applicatives

| Couche | Modules | Fichiers | Responsabilité |
|---|---|---|---|
| `api` | 8 | `docagent/extractors/api/__init__.py`, `docagent/extractors/api/base.py`, `docagent/extractors/api/express_extractor.py`, `docagent/extractors/api/fastapi_extractor.py`, `docagent/extractors/api/flask_extractor.py`, `docagent/extractors/api/nestjs_extractor.py`, `docagent/extractors/api/registry.py`, `docagent/extractors/api/spring_extractor.py` | Contient 8 module(s) dédiés à la couche `api`. |
| `data` | 5 | `docagent/cache/__init__.py`, `docagent/cache/database.py`, `docagent/cache/git_diff.py`, `docagent/cache/hash_cache.py`, `tests/test_drift_and_cache.py` | Contient 5 module(s) dédiés à la couche `data`. |
| `domain` | 4 | `docagent/ir/__init__.py`, `docagent/ir/models.py`, `docagent/llm/schemas.py`, `tests/test_ir_config_scanner.py` | Contient 4 module(s) dédiés à la couche `domain`. |
| `unknown` | 33 | `docagent/__init__.py`, `docagent/analyzers/__init__.py`, `docagent/analyzers/base.py`, `docagent/analyzers/go_analyzer.py`, `docagent/analyzers/java_analyzer.py`, `docagent/analyzers/python_analyzer.py`, `docagent/analyzers/registry.py`, `docagent/analyzers/ts_js_analyzer.py` | Contient 33 module(s) dédiés à la couche `unknown`. |
| `util` | 2 | `docagent/analyzers/treesitter_utils.py`, `docagent/config.py` | Contient 2 module(s) dédiés à la couche `util`. |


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
  end
  subgraph layer_data["Layer: data"]
    docagent_cache___init___py["docagent/cache/__init__.py"]
    docagent_cache_database_py["docagent/cache/database.py"]
    docagent_cache_git_diff_py["docagent/cache/git_diff.py"]
    docagent_cache_hash_cache_py["docagent/cache/hash_cache.py"]
    tests_test_drift_and_cache_py["tests/test_drift_and_cache.py"]
  end
  subgraph layer_domain["Layer: domain"]
    docagent_ir___init___py["docagent/ir/__init__.py"]
    docagent_ir_models_py["docagent/ir/models.py"]
    docagent_llm_schemas_py["docagent/llm/schemas.py"]
    tests_test_ir_config_scanner_py["tests/test_ir_config_scanner.py"]
  end
  subgraph layer_unknown["Layer: unknown"]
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
    docagent_llm_prompt_loader_py["docagent/llm/prompt_loader.py"]
    docagent_llm_providers_py["docagent/llm/providers.py"]
    docagent_pipeline_py["docagent/pipeline.py"]
    docagent_scanner___init___py["docagent/scanner/__init__.py"]
    docagent_scanner_scanner_py["docagent/scanner/scanner.py"]
    docagent_templates___init___py["docagent/templates/__init__.py"]
    tests___init___py["tests/__init__.py"]
    tests_test_analyzers_py["tests/test_analyzers.py"]
    tests_test_e2e_cli_py["tests/test_e2e_cli.py"]
    tests_test_extractors_openapi_py["tests/test_extractors_openapi.py"]
    tests_test_llm_and_module_docs_py["tests/test_llm_and_module_docs.py"]
    tests_test_readme_architecture_py["tests/test_readme_architecture.py"]
  end
  subgraph layer_util["Layer: util"]
    docagent_analyzers_treesitter_utils_py["docagent/analyzers/treesitter_utils.py"]
    docagent_config_py["docagent/config.py"]
  end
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
  docagent_generators_portal_py --> docagent_drift_detector_py
  docagent_generators_portal_py --> docagent_generators_architecture_py
  docagent_generators_portal_py --> docagent_ir_models_py
  docagent_generators_portal_py --> docagent_llm_base_py
  docagent_generators_portal_py --> docagent_llm_dataset_py
  docagent_generators_readme_py --> docagent_generators_module_docs_py
  docagent_generators_readme_py --> docagent_ir_models_py
  docagent_generators_readme_py --> docagent_llm_base_py
  docagent_generators_readme_py --> docagent_llm_prompt_loader_py
  docagent_generators_readme_py --> docagent_llm_schemas_py
  docagent_ir___init___py --> docagent_ir_models_py
  docagent_llm_base_py --> docagent_ir_models_py
  docagent_llm_dataset_py --> docagent_cache_database_py
  docagent_llm_dataset_py --> docagent_ir_models_py
  docagent_llm_dataset_py --> docagent_llm_prompt_loader_py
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
```

## Flux d'une requête type

```mermaid
sequenceDiagram
  actor Client
  participant API as API Layer
  participant Data as Data / Domain Layer
  Client->>API: HTTP Request
  API->>Data: Query / update models
  Data-->>API: Serialized schema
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
  BaseAPIExtractor {
    FrameworkKind framework
  }
  BaseAPIExtractor ||--o{ FrameworkKind : "framework"
  BaseAnalyzer {
    Language language
  }
  BaseAnalyzer ||--o{ Language : "language"
  CLIState {
    bool dry_run
    bool verbose
    ProviderName___None provider
    str___None model
    LanguageCode___None lang
    Path root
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
  DatasetSample {
    str id
    DatasetTask task
    str lang
    str provider
    str model
    str sha256
    str system_prompt
    str user_input
    str assistant_output
  }
  DependencyIR {
    str source_module
    str target_module
    list_str_ imported_symbols
    bool is_external
    DependencyKind kind
  }
  DocAgentConfig {
    LanguageCode language
    ProjectConfig project
    ScannerConfig scanner
    LLMConfig llm
    OutputConfig output
    DriftConfig drift
  }
  DocAgentConfig ||--o{ ProjectConfig : "project"
  DocAgentConfig ||--o{ ScannerConfig : "scanner"
  DocAgentConfig ||--o{ LLMConfig : "llm"
  DocAgentConfig ||--o{ OutputConfig : "output"
  DocAgentConfig ||--o{ DriftConfig : "drift"
  DriftCategory {
  }
  DriftConfig {
    bool fail_on_error
    bool fail_on_warning
    bool check_undocumented_symbols
    bool check_parameters
    bool check_types
    bool check_endpoints
    bool check_broken_links
  }
  DriftIssue {
    DriftSeverity severity
    DriftCategory category
    str target
    str___None doc_file
    str message
  }
  DriftIssue ||--o{ DriftCategory : "category"
  DriftReport {
    str project_name
    str generated_at
    int error_count
    int warning_count
    int info_count
    list_DriftIssue_ issues
  }
  DriftReport ||--o{ DriftIssue : "issues"
  EndpointIR {
    str id
    FrameworkKind framework
    HttpMethod method
    str path
    str handler_name
    str module_path
    str___None summary
    str___None description
    list_str_ tags
    list_ParameterIR_ parameters
    str___None request_body_schema
    list_ResponseSpecIR_ responses
  }
  EndpointIR ||--o{ FrameworkKind : "framework"
  EndpointIR ||--o{ HttpMethod : "method"
  EndpointIR ||--o{ ParameterIR : "parameters"
  EndpointIR ||--o{ ResponseSpecIR : "responses"
  EndpointIR ||--o{ SourceLocation : "location"
```


## Décisions et conventions

- Séparation explicite en couches (API, Service, Domaine, Données).
- Contratsby/Schémas fortement typés extraits statiquement.
