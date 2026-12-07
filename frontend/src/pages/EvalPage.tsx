import { useEffect, useState } from "react";
import { FlaskConical } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { api, EvalResult, Project } from "@/lib/api";

export function EvalPage({ t, project }: { t: Record<string, string>; project: Project | null }) {
  const [results, setResults] = useState<EvalResult[]>([]);
  const [provider, setProvider] = useState("mock");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api
      .listEvals()
      .then(setResults)
      .catch((err) => setError(err instanceof Error ? err.message : String(err)));
  }, []);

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
    </div>
  );
}
