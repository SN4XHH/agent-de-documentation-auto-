import { useCallback, useEffect, useState } from "react";
import { Cpu, FlaskConical, Play } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { api, EvalResult, Project, TrainingOverview } from "@/lib/api";

export function EvalPage({ t, project }: { t: Record<string, string>; project: Project | null }) {
  const [results, setResults] = useState<EvalResult[]>([]);
  const [provider, setProvider] = useState("mock");
  const [training, setTraining] = useState<TrainingOverview | null>(null);
  const [trainSamples, setTrainSamples] = useState(128);
  const [seq2seqSamples, setSeq2seqSamples] = useState(4096);
  const [seq2seqEpochs, setSeq2seqEpochs] = useState(6);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const refreshTraining = useCallback(() => {
    api.getTrainingOverview().then(setTraining).catch(() => {});
  }, []);

  useEffect(() => {
    api
      .listEvals()
      .then(setResults)
      .catch((err) => setError(err instanceof Error ? err.message : String(err)));
    refreshTraining();
  }, [refreshTraining]);

  useEffect(() => {
    if (!training?.running) return;
    const timer = setInterval(refreshTraining, 2500);
    return () => clearInterval(timer);
  }, [training?.running, refreshTraining]);

  async function handleStartLora() {
    setError(null);
    try {
      await api.startLoraTraining({ max_train_samples: trainSamples, max_eval_samples: 40, epochs: 1, promote: true });
      refreshTraining();
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  async function handleEvalLora() {
    setError(null);
    try {
      await api.evaluateLora(50);
      refreshTraining();
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  async function handleStartSeq2Seq() {
    setError(null);
    try {
      await api.startSeq2SeqTraining({ max_train_samples: seq2seqSamples, max_val_samples: 512, epochs: seq2seqEpochs });
      refreshTraining();
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  async function handleEvalSeq2Seq() {
    setError(null);
    try {
      await api.evaluateSeq2Seq(100);
      refreshTraining();
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  async function handleRunEval() {
    setLoading(true);
    setError(null);
    try {
      const created = await api.runEval({
        datasets_dir: "datasets",
        provider,
        lang: "en",
        project_id: project?.id ?? null,
      });
      setResults((prev) => [created, ...prev]);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }

  const latest = results[0];
  let perProject: Array<{
    project: string;
    tp: number;
    fp: number;
    fn: number;
    has_intentional_drift: boolean;
    detected_drift_categories: string[];
    avg_rouge_l: number;
  }> = [];
  if (latest) {
    try {
      perProject = JSON.parse(latest.details_json);
    } catch {
      perProject = [];
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader className="flex flex-row flex-wrap items-center justify-between gap-3">
          <CardTitle>{t.navEval}</CardTitle>
          <div className="flex items-center gap-2">
            <select
              aria-label={t.provider}
              value={provider}
              onChange={(e) => setProvider(e.target.value)}
              className="h-9 rounded-md border border-input bg-background px-3 text-sm"
            >
              <option value="mock">mock</option>
              <option value="seq2seq">seq2seq (from scratch)</option>
              <option value="finetuned">finetuned (LoRA)</option>
              <option value="gemini">gemini</option>
              <option value="openai">openai</option>
              <option value="anthropic">anthropic</option>
              <option value="ollama">ollama</option>
            </select>
            <Button onClick={handleRunEval} disabled={loading}>
              <FlaskConical className="h-4 w-4" />
              {loading ? t.loading : t.runEvaluation}
            </Button>
          </div>
        </CardHeader>
        {error && (
          <CardContent><p className="text-sm text-destructive">{t.errorPrefix}: {error}</p></CardContent>
        )}
      </Card>

      {latest && (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
          <Card><CardHeader><span className="text-xs text-muted-foreground">Precision</span></CardHeader><CardContent className="text-2xl font-bold">{(latest.endpoint_precision * 100).toFixed(1)}%</CardContent></Card>
          <Card><CardHeader><span className="text-xs text-muted-foreground">Recall</span></CardHeader><CardContent className="text-2xl font-bold">{(latest.endpoint_recall * 100).toFixed(1)}%</CardContent></Card>
          <Card><CardHeader><span className="text-xs text-muted-foreground">Endpoint F1</span></CardHeader><CardContent className="text-2xl font-bold">{(latest.endpoint_f1 * 100).toFixed(1)}%</CardContent></Card>
          <Card><CardHeader><span className="text-xs text-muted-foreground">Drift Accuracy</span></CardHeader><CardContent className="text-2xl font-bold">{(latest.drift_detection_accuracy * 100).toFixed(1)}%</CardContent></Card>
          <Card><CardHeader><span className="text-xs text-muted-foreground">ROUGE-L</span></CardHeader><CardContent className="text-2xl font-bold">{latest.rouge_l.toFixed(3)}</CardContent></Card>
        </div>
      )}

      {perProject.length > 0 && (
        <Card>
          <CardHeader><CardTitle>Dataset Breakdown ({perProject.length} projets)</CardTitle></CardHeader>
          <CardContent className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-border text-left text-xs uppercase text-muted-foreground">
                  <th className="py-2 pr-4">Project</th>
                  <th className="py-2 pr-4">Endpoints (TP/FP/FN)</th>
                  <th className="py-2 pr-4">Intentional Drift</th>
                  <th className="py-2 pr-4">Detected Categories</th>
                  <th className="py-2">ROUGE-L</th>
                </tr>
              </thead>
              <tbody>
                {perProject.map((item) => (
                  <tr key={item.project} className="border-b border-border/60">
                    <td className="py-2 pr-4 font-semibold">{item.project}</td>
                    <td className="py-2 pr-4 font-mono text-xs">{item.tp} / {item.fp} / {item.fn}</td>
                    <td className="py-2 pr-4"><Badge variant={item.has_intentional_drift ? "warning" : "success"}>{item.has_intentional_drift ? "yes" : "clean"}</Badge></td>
                    <td className="py-2 pr-4 font-mono text-xs">{item.detected_drift_categories.join(", ") || "—"}</td>
                    <td className="py-2 font-mono text-xs">{item.avg_rouge_l.toFixed(3)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </CardContent>
        </Card>
      )}

      <Card>
        <CardHeader className="flex flex-row flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-2">
            <Cpu className="h-5 w-5 text-primary" />
            <CardTitle>Modèle Seq2Seq Transformer from scratch (0 LLM pré-entraîné)</CardTitle>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <Badge variant={training?.seq2seq_available ? "success" : "warning"}>
              {training?.seq2seq_available ? "Modèle entraîné" : "Non entraîné"}
            </Badge>
            <Badge variant="outline">uses_pretrained_llm: false</Badge>
            <input
              type="number"
              min={100}
              max={200000}
              value={seq2seqSamples}
              onChange={(e) => setSeq2seqSamples(Number(e.target.value) || 12000)}
              className="h-9 w-24 rounded-md border border-input bg-background px-2 text-sm"
              title="Nombre d'exemples d'entraînement Seq2Seq"
            />
            <input
              type="number"
              min={1}
              max={30}
              value={seq2seqEpochs}
              onChange={(e) => setSeq2seqEpochs(Number(e.target.value) || 6)}
              className="h-9 w-16 rounded-md border border-input bg-background px-2 text-sm"
              title="Époques"
            />
            <Button size="sm" onClick={handleStartSeq2Seq} disabled={Boolean(training?.running)}>
              <Play className="h-4 w-4" />
              Entraîner Seq2Seq
            </Button>
            <Button
              size="sm"
              variant="secondary"
              onClick={handleEvalSeq2Seq}
              disabled={Boolean(training?.running) || !training?.seq2seq_available}
            >
              Évaluer sur test
            </Button>
          </div>
        </CardHeader>
        <CardContent className="space-y-4">
          {training?.seq2seq_training_summary && (
            <div className="grid gap-3 sm:grid-cols-4">
              <div className="rounded-md border border-border p-3">
                <div className="text-xs text-muted-foreground">Paramètres / Vocab BPE</div>
                <div className="text-sm font-mono font-semibold">
                  {Number(training.seq2seq_training_summary.total_params ?? 0).toLocaleString()} / {String(training.seq2seq_training_summary.vocab_size ?? "—")}
                </div>
              </div>
              <div className="rounded-md border border-border p-3">
                <div className="text-xs text-muted-foreground">Val Loss Init → Best</div>
                <div className="text-lg font-bold">
                  {String(training.seq2seq_training_summary.init_val_loss ?? "—")} → {String(training.seq2seq_training_summary.best_val_loss ?? "—")}
                </div>
              </div>
              <div className="rounded-md border border-border p-3">
                <div className="text-xs text-muted-foreground">Exemples / Époques</div>
                <div className="text-sm font-mono font-semibold">
                  {String(training.seq2seq_training_summary.train_samples ?? 0)} / {String(training.seq2seq_training_summary.epochs ?? 0)}
                </div>
              </div>
              <div className="rounded-md border border-border p-3">
                <div className="text-xs text-muted-foreground">Durée</div>
                <div className="text-lg font-bold">{String(training.seq2seq_training_summary.duration_seconds ?? "—")}s</div>
              </div>
            </div>
          )}

          {training?.seq2seq_status && training.seq2seq_status.status !== "completed" && (
            <div className="rounded-md border border-border p-3 text-xs font-mono text-muted-foreground">
              Statut: {String(training.seq2seq_status.status ?? "—")} · Progression: {String(training.seq2seq_status.progress ?? 0)}%
              {training.seq2seq_status.epoch ? ` · Époque ${String(training.seq2seq_status.epoch)}/${String(training.seq2seq_status.total_epochs ?? "?")}` : ""}
              {training.seq2seq_status.val_loss ? ` · val_loss=${String(training.seq2seq_status.val_loss)}` : ""}
            </div>
          )}

          {training?.seq2seq_evaluation && (
            <div className="overflow-x-auto rounded-md border border-border p-3">
              <div className="mb-2 text-sm font-semibold">
                Évaluation Seq2Seq sur {String(training.seq2seq_evaluation.test_samples ?? 0)} fonctions inédites (vs init aléatoire)
              </div>
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border text-left text-xs uppercase text-muted-foreground">
                    <th className="py-2 pr-4">Modèle</th>
                    <th className="py-2 pr-4">ROUGE-L</th>
                    <th className="py-2 pr-4">BLEU-4</th>
                    <th className="py-2 pr-4">Exact Match</th>
                    <th className="py-2">Latence (ms)</th>
                  </tr>
                </thead>
                <tbody>
                  {(() => {
                    const rand = (training.seq2seq_evaluation?.random_baseline_metrics || {}) as Record<string, unknown>;
                    const m = (training.seq2seq_evaluation?.metrics || {}) as Record<string, unknown>;
                    return (
                      <>
                        <tr className="border-b border-border/60">
                          <td className="py-2 pr-4 font-semibold">Baseline (poids aléatoires)</td>
                          <td className="py-2 pr-4 font-mono">{String(rand.rouge_l ?? "—")}</td>
                          <td className="py-2 pr-4 font-mono">{String(rand.bleu4 ?? "—")}</td>
                          <td className="py-2 pr-4 font-mono">—</td>
                          <td className="py-2 font-mono">—</td>
                        </tr>
                        <tr className="border-b border-border/60">
                          <td className="py-2 pr-4 font-semibold">Seq2Seq Transformer (from scratch)</td>
                          <td className="py-2 pr-4 font-mono">{String(m.rouge_l ?? "—")}</td>
                          <td className="py-2 pr-4 font-mono">{String(m.bleu4 ?? "—")}</td>
                          <td className="py-2 pr-4 font-mono">{String(m.exact_match ?? "—")}</td>
                          <td className="py-2 font-mono">{String(m.avg_latency_ms ?? "—")}</td>
                        </tr>
                      </>
                    );
                  })()}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="flex flex-row flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-2">
            <Cpu className="h-5 w-5 text-primary" />
            <CardTitle>Dataset CodeSearchNet-Python &amp; Entraînement LoRA (Qwen2.5-Coder-0.5B)</CardTitle>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <Badge variant={training?.adapter_available ? "success" : "warning"}>
              {training?.adapter_available ? "Adaptateur LoRA promu" : "Adaptateur non entraîné"}
            </Badge>
            <input
              type="number"
              min={8}
              max={50000}
              value={trainSamples}
              onChange={(e) => setTrainSamples(Number(e.target.value) || 128)}
              className="h-9 w-24 rounded-md border border-input bg-background px-2 text-sm"
              title="Nombre d'exemples d'entraînement"
            />
            <Button size="sm" onClick={handleStartLora} disabled={Boolean(training?.running)}>
              <Play className="h-4 w-4" />
              Entraîner LoRA
            </Button>
            <Button size="sm" variant="secondary" onClick={handleEvalLora} disabled={Boolean(training?.running) || !training?.adapter_available}>
              Comparer Base vs Affiné
            </Button>
          </div>
        </CardHeader>
        <CardContent className="space-y-4">
          {training?.dataset_stats && (
            <div className="grid gap-3 sm:grid-cols-4">
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Brut</div><div className="text-lg font-bold">{String(training.dataset_stats.raw_rows ?? "—")}</div></div>
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Retenus (nettoyés)</div><div className="text-lg font-bold">{String(training.dataset_stats.retained_total ?? "—")}</div></div>
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Train / Valid / Test</div><div className="text-sm font-mono font-semibold">{String(training.dataset_stats.train_count ?? 0)} / {String(training.dataset_stats.validation_count ?? 0)} / {String(training.dataset_stats.test_count ?? 0)}</div></div>
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Taille Parquet</div><div className="text-lg font-bold">{String(training.dataset_stats.processed_size_mb ?? "—")} MB</div></div>
            </div>
          )}

          {training?.training_summary && (
            <div className="grid gap-3 sm:grid-cols-4">
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Run LoRA</div><div className="text-sm font-mono font-semibold">{String(training.training_summary.run_id ?? "—")}</div></div>
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Loss Base → Affiné</div><div className="text-lg font-bold">{String(training.training_summary.base_eval_loss ?? "—")} → {String(training.training_summary.finetuned_eval_loss ?? "—")}</div></div>
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Params LoRA</div><div className="text-sm font-mono font-semibold">{String(training.training_summary.trainable_pct ?? "—")}%</div></div>
              <div className="rounded-md border border-border p-3"><div className="text-xs text-muted-foreground">Durée</div><div className="text-lg font-bold">{String(training.training_summary.duration_seconds ?? "—")}s</div></div>
            </div>
          )}

          {training?.lora_evaluation && (
            <div className="overflow-x-auto rounded-md border border-border p-3">
              <div className="mb-2 text-sm font-semibold">
                Comparaison contrôlée sur {String(training.lora_evaluation.test_samples ?? 0)} fonctions inédites (split test)
              </div>
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border text-left text-xs uppercase text-muted-foreground">
                    <th className="py-2 pr-4">Modèle</th>
                    <th className="py-2 pr-4">ROUGE-L</th>
                    <th className="py-2 pr-4">BLEU-4</th>
                    <th className="py-2 pr-4">Exact Match</th>
                    <th className="py-2">Latence (ms)</th>
                  </tr>
                </thead>
                <tbody>
                  {(["base_metrics", "finetuned_metrics"] as const).map((key) => {
                    const m = (training.lora_evaluation?.[key] || {}) as Record<string, unknown>;
                    return (
                      <tr key={key} className="border-b border-border/60">
                        <td className="py-2 pr-4 font-semibold">{key === "base_metrics" ? "Qwen2.5-Coder-0.5B (Base)" : "Qwen2.5-Coder-0.5B + LoRA (Affiné)"}</td>
                        <td className="py-2 pr-4 font-mono">{String(m.rouge_l ?? "—")}</td>
                        <td className="py-2 pr-4 font-mono">{String(m.bleu4 ?? "—")}</td>
                        <td className="py-2 pr-4 font-mono">{String(m.exact_match ?? "—")}</td>
                        <td className="py-2 font-mono">{String(m.avg_latency_ms ?? "—")}</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
