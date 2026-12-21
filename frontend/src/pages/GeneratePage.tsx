import { useEffect, useRef, useState } from "react";
import { Play, Calculator } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { api, EstimateOut, Job, openJobWebSocket, Project } from "@/lib/api";

export function GeneratePage({ t, project }: { t: Record<string, string>; project: Project | null }) {
  const [mode, setMode] = useState<"full" | "incremental">("full");
  const [provider, setProvider] = useState<string>(project?.provider || "mock");
  const [lang, setLang] = useState<"fr" | "en">(project?.language || "fr");
  const [estimate, setEstimate] = useState<EstimateOut | null>(null);
  const [job, setJob] = useState<Job | null>(null);
  const [logs, setLogs] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    if (project) {
      setProvider(project.provider);
      setLang(project.language);
    }
    return () => {
      wsRef.current?.close();
    };
  }, [project]);

  if (!project) {
    return <Card><CardContent className="p-6 text-sm text-muted-foreground">{t.noProjectSelected}</CardContent></Card>;
  }

  async function handleEstimate() {
    if (!project) return;
    setError(null);
    setLoading(true);
    try {
      const res = await api.estimate({ project_id: project.id, provider });
      setEstimate(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }

  async function handleStart() {
    if (!project) return;
    setError(null);
    setLoading(true);
    setLogs([]);
    try {
      const created = await api.startGenerate(project.id, { mode, provider, lang });
      setJob(created);
      setLogs([`[${created.status}] ${created.current_step} (${created.progress}%)`]);

      wsRef.current?.close();
      wsRef.current = openJobWebSocket(
        created.id,
        (ev) => {
          setJob((prev) => (prev ? { ...prev, ...ev } : prev));
          setLogs((prev) => [...prev, `[${ev.status || "update"}] ${ev.current_step || ""} (${ev.progress ?? 0}%)`]);
          if (ev.status === "completed" || ev.status === "failed") {
            setLoading(false);
          }
        },
        () => {
          // Fallback polling if WS fails
          const timer = setInterval(async () => {
            try {
              const latest = await api.getJob(created.id);
              setJob(latest);
              if (latest.status === "completed" || latest.status === "failed") {
                clearInterval(timer);
                setLoading(false);
              }
            } catch {
              clearInterval(timer);
              setLoading(false);
            }
          }, 800);
        }
      );
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>{t.startGeneration} — {project.name}</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex flex-wrap gap-3">
            <select
              aria-label="Mode"
              value={mode}
              onChange={(e) => setMode(e.target.value as "full" | "incremental")}
              className="h-9 rounded-md border border-input bg-background px-3 text-sm"
            >
              <option value="full">{t.modeFull}</option>
              <option value="incremental">{t.modeIncremental}</option>
            </select>
            <select
              aria-label={t.provider}
              value={provider}
              onChange={(e) => setProvider(e.target.value)}
              className="h-9 rounded-md border border-input bg-background px-3 text-sm"
            >
              <option value="gemini">gemini</option>
              <option value="openai">openai</option>
              <option value="anthropic">anthropic</option>
              <option value="ollama">ollama</option>
              <option value="seq2seq">seq2seq (from scratch)</option>
              <option value="finetuned">finetuned (LoRA)</option>
              <option value="mock">mock</option>
            </select>
            <select
              aria-label={t.language}
              value={lang}
              onChange={(e) => setLang(e.target.value as "fr" | "en")}
              className="h-9 rounded-md border border-input bg-background px-3 text-sm"
            >
              <option value="fr">fr</option>
              <option value="en">en</option>
            </select>
            <Button variant="secondary" onClick={handleEstimate} disabled={loading}>
              <Calculator className="h-4 w-4" />
              {t.estimateCost}
            </Button>
            <Button onClick={handleStart} disabled={loading}>
              <Play className="h-4 w-4" />
              {t.startGeneration}
            </Button>
          </div>
          {error && <p className="text-sm text-destructive">{t.errorPrefix}: {error}</p>}
        </CardContent>
      </Card>

      {estimate && (
        <Card>
          <CardHeader><CardTitle>{t.estimateCost}</CardTitle></CardHeader>
          <CardContent className="grid gap-3 sm:grid-cols-4 text-sm">
            <div>Modules: <strong>{estimate.modules_count}</strong></div>
            <div>Batches: <strong>{estimate.batches}</strong></div>
            <div>Tokens (in/out): <strong>{estimate.estimated_input_tokens} / {estimate.estimated_output_tokens}</strong></div>
            <div>Cost: <strong>${estimate.estimated_cost_usd.toFixed(6)}</strong></div>
          </CardContent>
        </Card>
      )}

      {job && (
        <Card>
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle>{t.liveProgress}</CardTitle>
            <Badge variant={job.status === "completed" ? "success" : job.status === "failed" ? "error" : "info"}>
              {job.status} · {job.progress}%
            </Badge>
          </CardHeader>
          <CardContent className="space-y-4">
            <Progress value={job.progress} />
            <div className="grid gap-2 sm:grid-cols-4 text-xs text-muted-foreground">
              <div>Modules: <strong className="text-foreground">{job.modules_processed}</strong></div>
              <div>Cache hits: <strong className="text-foreground">{job.cache_hits}</strong></div>
              <div>LLM calls: <strong className="text-foreground">{job.llm_calls}</strong></div>
              <div>Tokens: <strong className="text-foreground">{job.tokens_used}</strong></div>
            </div>
            <pre className="max-h-48 overflow-y-auto rounded-lg border border-border bg-background p-3 text-xs font-mono">
              {logs.join("\n")}
            </pre>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
