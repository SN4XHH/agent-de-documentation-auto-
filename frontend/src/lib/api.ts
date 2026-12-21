export interface Project {
  id: string;
  name: string;
  root_path: string;
  description: string;
  language: "fr" | "en";
  provider: "gemini" | "openai" | "anthropic" | "ollama" | "seq2seq" | "finetuned" | "mock";
  model: string | null;
  created_at: string;
  updated_at: string;
}

export interface Job {
  id: string;
  project_id: string;
  mode: string;
  status: string;
  provider: string;
  model: string | null;
  progress: number;
  current_step: string;
  modules_processed: number;
  cache_hits: number;
  llm_calls: number;
  tokens_used: number;
  estimated_cost_usd: number;
  error_message: string | null;
  started_at: string;
  finished_at: string | null;
}

export interface DocumentSummary {
  id: string;
  project_id: string;
  path: string;
  doc_type: string;
  version: number;
  sha256: string;
  created_at: string;
}

export interface DocumentDetail extends DocumentSummary {
  content: string;
  versions: DocumentSummary[];
}

export interface DriftIssue {
  id: string;
  project_id: string;
  run_id: string | null;
  severity: "error" | "warning" | "info";
  category: string;
  target: string;
  doc_file: string | null;
  message: string;
  resolved: boolean;
  created_at: string;
}

export interface EvalResult {
  id: string;
  project_id: string | null;
  dataset_name: string;
  provider: string;
  model: string;
  endpoint_precision: number;
  endpoint_recall: number;
  endpoint_f1: number;
  drift_detection_accuracy: number;
  rouge_l: number;
  details_json: string;
  created_at: string;
}

export interface ProviderInfo {
  name: string;
  default_model: string;
  env_var: string | null;
  configured: boolean;
}

export interface EstimateOut {
  provider: string;
  model: string;
  modules_count: number;
  batches: number;
  estimated_input_tokens: number;
  estimated_output_tokens: number;
  estimated_cost_usd: number;
}

export interface DashboardStats {
  projects_count: number;
  runs_count: number;
  documents_count: number;
  open_drift_errors: number;
  health_score: number;
  latest_eval: EvalResult | null;
  recent_runs: Job[];
}

export interface ProjectHealth {
  project_id: string;
  score: number;
  documents_count: number;
  error_count: number;
  warning_count: number;
  has_openapi: boolean;
  has_architecture: boolean;
}

export interface AskResponse {
  answer: string;
  cited_modules: string[];
  cited_symbols: string[];
  confidence: string;
  provider: string;
  model: string;
  tokens: number;
}

export interface TrainingOverview {
  running: boolean;
  adapter_available: boolean;
  model_card: Record<string, unknown> | null;
  dataset_stats: Record<string, unknown> | null;
  status: Record<string, unknown> | null;
  training_summary: Record<string, unknown> | null;
  lora_evaluation: Record<string, unknown> | null;
  seq2seq_available?: boolean;
  seq2seq_model_card?: Record<string, unknown> | null;
  seq2seq_status?: Record<string, unknown> | null;
  seq2seq_training_summary?: Record<string, unknown> | null;
  seq2seq_evaluation?: Record<string, unknown> | null;
}

const API_BASE = import.meta.env.VITE_API_URL || "/api";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const resp = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...(init?.headers || {}) },
    ...init,
  });
  if (!resp.ok) {
    let detail = resp.statusText;
    try {
      const errBody = await resp.json();
      detail = errBody.detail || errBody.error || detail;
    } catch {
      // ignore json parse failure
    }
    throw new Error(`${resp.status}: ${detail}`);
  }
  if (resp.status === 204) {
    return undefined as T;
  }
  return (await resp.json()) as T;
}

export const api = {
  getDashboard: () => request<DashboardStats>("/dashboard"),
  getProviders: () => request<ProviderInfo[]>("/providers"),
  listProjects: () => request<Project[]>("/projects"),
  createProject: (payload: {
    name: string;
    root_path: string;
    description?: string;
    language: "fr" | "en";
    provider: string;
    model?: string | null;
  }) => request<Project>("/projects", { method: "POST", body: JSON.stringify(payload) }),
  updateProject: (id: string, payload: Partial<Project>) =>
    request<Project>(`/projects/${id}`, { method: "PATCH", body: JSON.stringify(payload) }),
  deleteProject: (id: string) => request<void>(`/projects/${id}`, { method: "DELETE" }),
  estimate: (payload: { project_id: string; provider: string; model?: string | null }) =>
    request<EstimateOut>("/estimate", { method: "POST", body: JSON.stringify(payload) }),
  startGenerate: (
    projectId: string,
    payload: { mode: "full" | "incremental"; provider?: string; model?: string | null; lang?: "fr" | "en" }
  ) => request<Job>(`/projects/${projectId}/generate`, { method: "POST", body: JSON.stringify(payload) }),
  listRuns: (projectId: string) => request<Job[]>(`/projects/${projectId}/runs`),
  getJob: (jobId: string) => request<Job>(`/jobs/${jobId}`),
  listDocs: (projectId: string) => request<DocumentSummary[]>(`/projects/${projectId}/docs`),
  getDoc: (projectId: string, path: string) =>
    request<DocumentDetail>(`/projects/${projectId}/docs/${encodeURI(path)}`),
  getDocVersion: (projectId: string, docId: string) =>
    request<DocumentDetail>(`/projects/${projectId}/doc-versions/${docId}`),
  updateDoc: (projectId: string, path: string, content: string) =>
    request<DocumentDetail>(`/projects/${projectId}/docs/${encodeURI(path)}`, {
      method: "PUT",
      body: JSON.stringify({ content }),
    }),
  getOpenApi: (projectId: string) => request<Record<string, unknown>>(`/projects/${projectId}/openapi`),
  getDiff: (projectId: string) => request<Array<{ path: string; diff: string }>>(`/projects/${projectId}/diff`),
  runCheck: (projectId: string) =>
    request<{ project_id: string; error_count: number; warning_count: number; info_count: number; issues: DriftIssue[] }>(
      `/projects/${projectId}/check`,
      { method: "POST" }
    ),
  getDrift: (projectId: string, severity?: string) =>
    request<DriftIssue[]>(
      `/projects/${projectId}/drift${severity && severity !== "all" ? `?severity=${severity}` : ""}`
    ),
  runEval: (payload: { datasets_dir?: string; provider?: string; lang?: "fr" | "en"; project_id?: string | null }) =>
    request<EvalResult>("/eval/run", { method: "POST", body: JSON.stringify(payload) }),
  listEvals: () => request<EvalResult[]>("/eval"),
  getProjectHealth: (projectId: string) => request<ProjectHealth>(`/projects/${projectId}/health`),
  askProject: (
    projectId: string,
    payload: { question: string; provider?: string; lang?: "fr" | "en" }
  ) => request<AskResponse>(`/projects/${projectId}/ask`, { method: "POST", body: JSON.stringify(payload) }),
  getTrainingOverview: () => request<TrainingOverview>("/training/overview"),
  startLoraTraining: (payload: { max_train_samples?: number; max_eval_samples?: number; epochs?: number; promote?: boolean }) =>
    request<{ started: boolean; pid: number }>("/training/start", { method: "POST", body: JSON.stringify(payload) }),
  evaluateLora: (maxSamples: number = 50) =>
    request<{ started: boolean; pid: number }>(`/training/evaluate?max_samples=${maxSamples}`, { method: "POST" }),
  startSeq2SeqTraining: (payload: { max_train_samples?: number; max_val_samples?: number; epochs?: number }) =>
    request<{ started: boolean; pid: number }>("/training/seq2seq/start", { method: "POST", body: JSON.stringify(payload) }),
  evaluateSeq2Seq: (maxSamples: number = 100) =>
    request<{ started: boolean; pid: number }>(`/training/seq2seq/evaluate?max_samples=${maxSamples}`, { method: "POST" }),
};

export function openJobWebSocket(
  jobId: string,
  onEvent: (data: Partial<Job> & { run_id?: string }) => void,
  onError: () => void
): WebSocket {
  const base = import.meta.env.VITE_API_URL;
  let wsUrl: string;
  if (base && base.startsWith("http")) {
    wsUrl = `${base.replace(/^http/, "ws")}/jobs/${jobId}/stream`;
  } else {
    const proto = window.location.protocol === "https:" ? "wss:" : "ws:";
    wsUrl = `${proto}//${window.location.host}/api/jobs/${jobId}/stream`;
  }
  const ws = new WebSocket(wsUrl);
  ws.onmessage = (ev) => {
    try {
      onEvent(JSON.parse(ev.data));
    } catch {
      // ignore malformed frames
    }
  };
  ws.onerror = () => onError();
  return ws;
}
