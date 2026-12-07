import { FormEvent, useEffect, useState } from "react";
import { Activity, AlertTriangle, FileText, FolderGit2, Sparkles } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { api, AskResponse, DashboardStats, Project, ProjectHealth } from "@/lib/api";

export function DashboardPage({ t, project }: { t: Record<string, string>; project: Project | null }) {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [health, setHealth] = useState<ProjectHealth | null>(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState<AskResponse | null>(null);
  const [asking, setAsking] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    api
      .getDashboard()
      .then((data) => {
        setStats(data);
        setError(null);
      })
      .catch((err) => setError(err instanceof Error ? err.message : String(err)))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    if (!project) {
      setHealth(null);
      return;
    }
    api
      .getProjectHealth(project.id)
      .then(setHealth)
      .catch(() => setHealth(null));
  }, [project]);

  async function handleAsk(e: FormEvent) {
    e.preventDefault();
    if (!project || !question.trim()) return;
    setAsking(true);
    try {
      const res = await api.askProject(project.id, {
        question,
        provider: project.provider,
        lang: project.language,
      });
      setAnswer(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setAsking(false);
    }
  }

  if (loading) return <div className="p-6 text-sm text-muted-foreground">{t.loading}</div>;
  if (error) return <div className="rounded-lg border border-destructive/40 bg-destructive/10 p-4 text-sm text-destructive">{t.errorPrefix}: {error}</div>;
  if (!stats) return null;

  const kpis = [
    { label: t.projectsCount, val: stats.projects_count, icon: FolderGit2 },
    { label: t.runsCount, val: stats.runs_count, icon: Activity },
    { label: t.docsCount, val: stats.documents_count, icon: FileText },
    { label: t.driftErrors, val: stats.open_drift_errors, icon: AlertTriangle },
  ];

  const activeScore = health?.score ?? stats.health_score ?? 100;
  const strokeColor = activeScore >= 85 ? "#10b981" : activeScore >= 60 ? "#f59e0b" : "#ef4444";

  return (
    <div className="space-y-6">
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
        {kpis.map((k) => {
          const Icon = k.icon;
          return (
            <Card key={k.label} className="bg-card/80 backdrop-blur border-border/80 hover:border-primary/40 transition">
              <CardHeader className="flex flex-row items-center justify-between pb-2">
                <span className="text-xs font-medium uppercase tracking-wider text-muted-foreground">{k.label}</span>
                <Icon className="h-4 w-4 text-primary" />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold">{k.val}</div>
              </CardContent>
            </Card>
          );
        })}

        <Card className="bg-gradient-to-br from-primary/15 via-card to-card border-primary/30">
          <CardHeader className="pb-1">
            <span className="text-xs font-medium uppercase tracking-wider text-muted-foreground">{t.healthScore}</span>
          </CardHeader>
          <CardContent className="flex items-center gap-3">
            <svg viewBox="0 0 36 36" className="h-11 w-11 -rotate-90">
              <circle cx="18" cy="18" r="15" fill="none" stroke="currentColor" strokeWidth="3.5" className="text-secondary" />
              <circle
                cx="18"
                cy="18"
                r="15"
                fill="none"
                stroke={strokeColor}
                strokeWidth="3.5"
                strokeDasharray={`${(activeScore / 100) * 94.2} 94.2`}
                strokeLinecap="round"
              />
            </svg>
            <div>
              <div className="text-2xl font-bold">{activeScore}%</div>
              <div className="text-[11px] text-muted-foreground truncate max-w-[110px]">
                {project ? project.name : "Global"}
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {project && (
        <Card className="border-primary/30 bg-gradient-to-r from-primary/5 via-card to-card">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Sparkles className="h-4 w-4 text-primary" />
              {t.askAssistant} — {project.name}
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <form onSubmit={handleAsk} className="flex gap-2">
              <Input
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder={t.askPlaceholder}
              />
              <Button type="submit" disabled={asking || !question.trim()}>
                {asking ? t.loading : t.askSubmit}
              </Button>
            </form>
            {answer && (
              <div className="rounded-xl border border-border bg-background/80 p-4 text-sm space-y-2">
                <div className="flex flex-wrap items-center gap-2 text-xs text-muted-foreground">
                  <Badge variant="info">{answer.provider} / {answer.model}</Badge>
                  <Badge variant="success">confidence: {answer.confidence}</Badge>
                  <span>{answer.tokens} tokens</span>
                </div>
                <p className="leading-relaxed">{answer.answer}</p>
                {(answer.cited_modules.length > 0 || answer.cited_symbols.length > 0) && (
                  <div className="flex flex-wrap gap-1.5 pt-1 text-xs">
                    {answer.cited_modules.map((m) => (
                      <Badge key={m} variant="outline">{m}</Badge>
                    ))}
                    {answer.cited_symbols.map((s) => (
                      <Badge key={s} variant="default">{s}</Badge>
                    ))}
                  </div>
                )}
              </div>
            )}
          </CardContent>
        </Card>
      )}

      {stats.latest_eval && (
        <Card>
          <CardHeader>
            <CardTitle>{t.latestEval} ({stats.latest_eval.dataset_name})</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-3 sm:grid-cols-4 text-sm">
            <div><span className="text-muted-foreground">Endpoint Precision:</span> <strong>{(stats.latest_eval.endpoint_precision * 100).toFixed(1)}%</strong></div>
            <div><span className="text-muted-foreground">Endpoint Recall:</span> <strong>{(stats.latest_eval.endpoint_recall * 100).toFixed(1)}%</strong></div>
            <div><span className="text-muted-foreground">Drift Accuracy:</span> <strong>{(stats.latest_eval.drift_detection_accuracy * 100).toFixed(1)}%</strong></div>
            <div><span className="text-muted-foreground">ROUGE-L:</span> <strong>{stats.latest_eval.rouge_l.toFixed(3)}</strong></div>
          </CardContent>
        </Card>
      )}

      <Card>
        <CardHeader>
          <CardTitle>{t.recentRuns}</CardTitle>
        </CardHeader>
        <CardContent>
          {stats.recent_runs.length === 0 ? (
            <p className="text-sm text-muted-foreground">—</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border text-left text-xs uppercase text-muted-foreground">
                    <th className="py-2 pr-4">Mode</th>
                    <th className="py-2 pr-4">Provider</th>
                    <th className="py-2 pr-4">Status</th>
                    <th className="py-2 pr-4">Modules</th>
                    <th className="py-2 pr-4">Tokens</th>
                  </tr>
                </thead>
                <tbody>
                  {stats.recent_runs.map((r) => (
                    <tr key={r.id} className="border-b border-border/60">
                      <td className="py-2 pr-4 font-mono text-xs">{r.mode}</td>
                      <td className="py-2 pr-4">{r.provider}</td>
                      <td className="py-2 pr-4">
                        <Badge variant={r.status === "completed" ? "success" : r.status === "failed" ? "error" : "info"}>
                          {r.status}
                        </Badge>
                      </td>
                      <td className="py-2 pr-4">{r.modules_processed}</td>
                      <td className="py-2 pr-4">{r.tokens_used}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
