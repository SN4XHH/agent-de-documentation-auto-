import { useEffect, useState } from "react";
import { ShieldAlert } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Input } from "@/components/ui/input";
import { api, DriftIssue, Project } from "@/lib/api";

export function DriftPage({ t, project }: { t: Record<string, string>; project: Project | null }) {
  const [issues, setIssues] = useState<DriftIssue[]>([]);
  const [severity, setSeverity] = useState<string>("all");
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!project) return;
    setLoading(true);
    api
      .getDrift(project.id, severity)
      .then((rows) => {
        setIssues(rows);
        setError(null);
      })
      .catch((err) => setError(err instanceof Error ? err.message : String(err)))
      .finally(() => setLoading(false));
  }, [project, severity]);

  if (!project) {
    return <Card><CardContent className="p-6 text-sm text-muted-foreground">{t.noProjectSelected}</CardContent></Card>;
  }

  async function handleRunCheck() {
    if (!project) return;
    setLoading(true);
    setError(null);
    try {
      const res = await api.runCheck(project.id);
      setIssues(severity === "all" ? res.issues : res.issues.filter((i) => i.severity === severity));
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }

  const filtered = issues.filter(
    (i) =>
      !query.trim() ||
      i.target.toLowerCase().includes(query.toLowerCase()) ||
      i.message.toLowerCase().includes(query.toLowerCase()) ||
      i.category.toLowerCase().includes(query.toLowerCase())
  );

  return (
    <div className="space-y-4">
      <Card>
        <CardHeader className="flex flex-row flex-wrap items-center justify-between gap-3">
          <CardTitle>{t.navDrift} — {project.name}</CardTitle>
          <div className="flex flex-wrap items-center gap-2">
            {(["all", "error", "warning", "info"] as const).map((sev) => (
              <Button key={sev} size="sm" variant={severity === sev ? "default" : "secondary"} onClick={() => setSeverity(sev)}>
                {sev === "all" ? t.filterAll : sev}
              </Button>
            ))}
            <Input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Filter..."
              className="w-44"
            />
            <Button size="sm" onClick={handleRunCheck} disabled={loading}>
              <ShieldAlert className="h-4 w-4" />
              {t.runCheck}
            </Button>
          </div>
        </CardHeader>
        <CardContent>
          {error && <p className="mb-3 text-sm text-destructive">{t.errorPrefix}: {error}</p>}
          {loading ? (
            <p className="text-sm text-muted-foreground">{t.loading}</p>
          ) : filtered.length === 0 ? (
            <p className="text-sm text-emerald-400">0 drift issues.</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border text-left text-xs uppercase text-muted-foreground">
                    <th className="py-2 pr-4">Severity</th>
                    <th className="py-2 pr-4">Category</th>
                    <th className="py-2 pr-4">Target</th>
                    <th className="py-2">Message</th>
                  </tr>
                </thead>
                <tbody>
                  {filtered.map((issue) => (
                    <tr key={issue.id} className="border-b border-border/60">
                      <td className="py-2 pr-4">
                        <Badge variant={issue.severity === "error" ? "error" : issue.severity === "warning" ? "warning" : "info"}>
                          {issue.severity}
                        </Badge>
                      </td>
                      <td className="py-2 pr-4 font-mono text-xs">{issue.category}</td>
                      <td className="py-2 pr-4 font-mono text-xs">{issue.target}</td>
                      <td className="py-2 text-xs">{issue.message}</td>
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
