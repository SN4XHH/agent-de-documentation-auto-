import { useCallback, useEffect, useState } from "react";
import { marked } from "marked";
import { AlertTriangle, Clock, FileCode2, History, RefreshCw, Save, ShieldAlert } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Input } from "@/components/ui/input";
import { MermaidDiagram } from "@/components/MermaidDiagram";
import {
  api,
  DocumentDetail,
  DocumentSummary,
  DriftIssue,
  Job,
  Project,
  ProjectHealth,
} from "@/lib/api";

type DocTab = "preview" | "edit" | "openapi" | "mermaid" | "diff" | "failures" | "history";

export function DocsPage({ t, project }: { t: Record<string, string>; project: Project | null }) {
  const [docs, setDocs] = useState<DocumentSummary[]>([]);
  const [selectedPath, setSelectedPath] = useState<string | null>(null);
  const [docDetail, setDocDetail] = useState<DocumentDetail | null>(null);
  const [historicalPreview, setHistoricalPreview] = useState<DocumentDetail | null>(null);
  const [draftContent, setDraftContent] = useState("");
  const [openapi, setOpenapi] = useState<Record<string, unknown> | null>(null);
  const [diffs, setDiffs] = useState<Array<{ path: string; diff: string }>>([]);
  const [driftIssues, setDriftIssues] = useState<DriftIssue[]>([]);
  const [runs, setRuns] = useState<Job[]>([]);
  const [health, setHealth] = useState<ProjectHealth | null>(null);
  const [treeFilter, setTreeFilter] = useState("");
  const [sevFilter, setSevFilter] = useState<"all" | "error" | "warning" | "info">("all");
  const [tab, setTab] = useState<DocTab>("preview");
  const [loading, setLoading] = useState(false);
  const [checking, setChecking] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadProjectWorkspace = useCallback(async (projId: string) => {
    setLoading(true);
    setDocDetail(null);
    setHistoricalPreview(null);
    setSelectedPath(null);
    try {
      const [docList, oa, df, drifts, projectRuns, projHealth] = await Promise.all([
        api.listDocs(projId),
        api.getOpenApi(projId),
        api.getDiff(projId),
        api.getDrift(projId),
        api.listRuns(projId),
        api.getProjectHealth(projId),
      ]);
      setDocs(docList);
      setOpenapi(oa);
      setDiffs(df);
      setDriftIssues(drifts);
      setRuns(projectRuns);
      setHealth(projHealth);
      const defaultDoc = docList.find((d) => d.path === "README.md") || docList[0];
      if (defaultDoc) setSelectedPath(defaultDoc.path);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (!project) return;
    loadProjectWorkspace(project.id);
  }, [project, loadProjectWorkspace]);

  useEffect(() => {
    if (!project || !selectedPath) return;
    setHistoricalPreview(null);
    api
      .getDoc(project.id, selectedPath)
      .then((detail) => {
        setDocDetail(detail);
        setDraftContent(detail.content);
      })
      .catch((err) => setError(err instanceof Error ? err.message : String(err)));
  }, [project, selectedPath]);

  if (!project) {
    return (
      <Card>
        <CardContent className="p-6 text-sm text-muted-foreground">{t.noProjectSelected}</CardContent>
      </Card>
    );
  }

  async function handleSaveVersion() {
    if (!project || !selectedPath) return;
    setError(null);
    try {
      const updated = await api.updateDoc(project.id, selectedPath, draftContent);
      setDocDetail(updated);
      setDocs((prev) =>
        prev.map((item) => (item.path === updated.path ? { ...item, version: updated.version, sha256: updated.sha256 } : item))
      );
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  async function handleLoadHistoricalVersion(docId: string) {
    if (!project) return;
    setError(null);
    try {
      const ver = await api.getDocVersion(project.id, docId);
      setHistoricalPreview(ver);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  async function handleRunProjectCheck() {
    if (!project) return;
    setChecking(true);
    setError(null);
    try {
      const res = await api.runCheck(project.id);
      setDriftIssues(res.issues);
      const updatedHealth = await api.getProjectHealth(project.id);
      setHealth(updatedHealth);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setChecking(false);
    }
  }

  const activeDoc = historicalPreview || docDetail;
  const mermaidBlocks =
    (activeDoc?.content || "")
      .match(/```mermaid\n([\s\S]*?)```/g)
      ?.map((block) => block.replace(/^```mermaid\n/, "").replace(/```$/, "").trim()) || [];

  const pathsObj =
    (openapi?.paths as Record<
      string,
      Record<
        string,
        {
          summary?: string;
          description?: string;
          parameters?: Array<{ name: string; in: string; required?: boolean }>;
          responses?: Record<string, { description?: string }>;
        }
      >
    >) || {};

  const filteredDocs = docs.filter(
    (d) => !treeFilter.trim() || d.path.toLowerCase().includes(treeFilter.toLowerCase())
  );
  const failedRuns = runs.filter((r) => r.status === "failed");
  const errorDriftCount = driftIssues.filter((i) => i.severity === "error").length;
  const warningDriftCount = driftIssues.filter((i) => i.severity === "warning").length;
  const filteredIssues = driftIssues.filter((i) => sevFilter === "all" || i.severity === sevFilter);

  return (
    <div className="space-y-4">
      {/* Detailed Project Summary & Health Strip */}
      <Card className="border-border/80 bg-card/90">
        <CardContent className="flex flex-wrap items-center justify-between gap-4 p-4">
          <div className="space-y-1">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-base font-bold">{project.name}</span>
              <Badge variant="outline">{project.provider}</Badge>
              <Badge variant="outline">{project.language}</Badge>
              {health && (
                <Badge variant={health.score >= 85 ? "success" : health.score >= 60 ? "warning" : "error"}>
                  {t.healthScore}: {health.score}%
                </Badge>
              )}
            </div>
            <div className="font-mono text-xs text-muted-foreground break-all">{project.root_path}</div>
          </div>

          <div className="flex flex-wrap items-center gap-2 text-xs">
            <Badge variant="outline">{docs.length} document(s)</Badge>
            <Badge variant={health?.has_openapi ? "success" : "warning"}>
              OpenAPI {health?.has_openapi ? "OK" : "absent"}
            </Badge>
            <Badge variant={health?.has_architecture ? "success" : "warning"}>
              Architecture {health?.has_architecture ? "OK" : "absente"}
            </Badge>
            <Badge variant={errorDriftCount > 0 || failedRuns.length > 0 ? "error" : "success"}>
              {errorDriftCount} erreur(s) · {warningDriftCount} warning(s) · {failedRuns.length} échec(s) run
            </Badge>
            <Button size="sm" variant="secondary" onClick={handleRunProjectCheck} disabled={checking}>
              <RefreshCw className={`h-3.5 w-3.5 ${checking ? "animate-spin" : ""}`} />
              {t.runCheck}
            </Button>
          </div>
        </CardContent>
      </Card>

      {(errorDriftCount > 0 || failedRuns.length > 0) && (
        <div className="flex items-center justify-between rounded-xl border border-destructive/40 bg-destructive/10 px-4 py-2.5 text-sm">
          <div className="flex items-center gap-2 text-rose-300">
            <AlertTriangle className="h-4 w-4 shrink-0" />
            <span>
              <strong>{errorDriftCount}</strong> écart(s) critique(s) et <strong>{failedRuns.length}</strong> run(s) en échec détecté(s) sur ce projet.
            </span>
          </div>
          <Button size="sm" variant="destructive" onClick={() => setTab("failures")}>
            Voir les failles
          </Button>
        </div>
      )}

      <div className="grid gap-4 lg:grid-cols-4">
        <Card className="lg:col-span-1">
          <CardHeader className="pb-2">
            <CardTitle>{t.filesTree}</CardTitle>
            <Input
              value={treeFilter}
              onChange={(e) => setTreeFilter(e.target.value)}
              placeholder="Filtrer fichiers..."
              className="mt-2 h-8 text-xs"
            />
          </CardHeader>
          <CardContent className="max-h-[620px] space-y-1 overflow-y-auto">
            {loading && <p className="text-xs text-muted-foreground">{t.loading}</p>}
            {!loading && filteredDocs.length === 0 && (
              <p className="text-xs text-muted-foreground">
                Aucun document généré pour ce projet. Lancez une génération ou consultez l&apos;onglet Failles &amp; Écarts.
              </p>
            )}
            {filteredDocs.map((d) => (
              <button
                key={d.id}
                onClick={() => setSelectedPath(d.path)}
                className={`flex w-full flex-col gap-1 rounded-md px-2.5 py-2 text-left text-xs transition ${
                  selectedPath === d.path ? "bg-primary/15 text-primary font-semibold" : "hover:bg-secondary"
                }`}
              >
                <div className="flex w-full items-center justify-between gap-2">
                  <span className="flex items-center gap-1.5 truncate">
                    <FileCode2 className="h-3.5 w-3.5 shrink-0" />
                    <span className="truncate">{d.path}</span>
                  </span>
                  <Badge variant="outline">v{d.version}</Badge>
                </div>
                <div className="flex items-center justify-between text-[10px] text-muted-foreground">
                  <span>{d.doc_type}</span>
                  <span className="font-mono">{d.sha256.slice(0, 8)}</span>
                </div>
              </button>
            ))}
          </CardContent>
        </Card>

        <Card className="lg:col-span-3">
          <CardHeader className="flex flex-row flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap gap-1.5">
              {(
                [
                  ["preview", t.tabMarkdown],
                  ["edit", t.tabEdit],
                  ["openapi", t.tabOpenAPI],
                  ["mermaid", t.tabMermaid],
                  ["diff", t.tabDiff],
                  ["failures", `${t.tabFailures} (${driftIssues.length + failedRuns.length})`],
                  ["history", `${t.tabHistory} (${runs.length})`],
                ] as Array<[DocTab, string]>
              ).map(([k, label]) => (
                <Button
                  key={k}
                  size="sm"
                  variant={tab === k ? "default" : "secondary"}
                  onClick={() => {
                    setTab(k);
                    if (k === "mermaid") {
                      const archDoc = docs.find((d) => d.path.endsWith("ARCHITECTURE.md"));
                      if (archDoc && selectedPath !== archDoc.path) {
                        setSelectedPath(archDoc.path);
                      }
                    }
                  }}
                >
                  {label}
                </Button>
              ))}
            </div>
            {activeDoc && (
              <div className="flex items-center gap-2">
                <Badge variant="outline">
                  {activeDoc.path} · v{activeDoc.version}
                </Badge>
                {historicalPreview && (
                  <Button size="sm" variant="ghost" onClick={() => setHistoricalPreview(null)}>
                    Revenir à la dernière version
                  </Button>
                )}
              </div>
            )}
          </CardHeader>

          <CardContent>
            {error && (
              <p className="mb-3 text-sm text-destructive">
                {t.errorPrefix}: {error}
              </p>
            )}

            {tab === "preview" && activeDoc && (
              <div className="space-y-3">
                <div className="flex flex-wrap items-center justify-between rounded-lg border border-border bg-background/60 px-3 py-2 text-xs text-muted-foreground">
                  <span>Type: <strong className="text-foreground">{activeDoc.doc_type}</strong> · SHA-256: <code className="text-foreground">{activeDoc.sha256.slice(0, 12)}</code></span>
                  <span>Créé le: {new Date(activeDoc.created_at).toLocaleString()}</span>
                </div>
                <div
                  className="prose prose-invert max-w-none space-y-2 text-sm leading-relaxed"
                  dangerouslySetInnerHTML={{ __html: marked.parse(activeDoc.content) as string }}
                />
              </div>
            )}

            {tab === "edit" && docDetail && (
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs text-muted-foreground">
                    Versions enregistrées : {docDetail.versions.map((v) => `v${v.version}`).join(", ")}
                  </span>
                  <Button size="sm" onClick={handleSaveVersion}>
                    <Save className="h-3.5 w-3.5" />
                    {t.saveVersion}
                  </Button>
                </div>
                <textarea
                  value={draftContent}
                  onChange={(e) => setDraftContent(e.target.value)}
                  rows={18}
                  className="w-full rounded-lg border border-border bg-background p-3 font-mono text-xs"
                />
              </div>
            )}

            {tab === "openapi" && (
              <div className="space-y-3">
                {Object.entries(pathsObj).length === 0 ? (
                  <p className="text-sm text-muted-foreground">Aucun endpoint OpenAPI détecté sur ce projet.</p>
                ) : (
                  Object.entries(pathsObj).map(([path, methods]) =>
                    Object.entries(methods).map(([method, op]) => (
                      <div key={`${method}-${path}`} className="rounded-lg border border-border bg-background/50 p-3.5 text-sm space-y-2">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <div className="flex items-center gap-3">
                            <Badge variant={method === "get" ? "success" : method === "post" ? "info" : "warning"}>
                              {method.toUpperCase()}
                            </Badge>
                            <code className="font-mono text-xs font-semibold">{path}</code>
                          </div>
                          <span className="text-xs text-muted-foreground">{op.summary || "—"}</span>
                        </div>
                        {op.description && <p className="text-xs text-muted-foreground">{op.description}</p>}
                        {op.parameters && op.parameters.length > 0 && (
                          <div className="flex flex-wrap gap-1.5 text-[11px]">
                            {op.parameters.map((p) => (
                              <Badge key={`${p.in}-${p.name}`} variant="outline">
                                {p.in}: {p.name}{p.required ? "*" : ""}
                              </Badge>
                            ))}
                          </div>
                        )}
                      </div>
                    ))
                  )
                )}
              </div>
            )}

            {tab === "mermaid" && (
              <div className="space-y-4">
                {mermaidBlocks.length === 0 ? (
                  <p className="text-sm text-muted-foreground">
                    Sélectionnez <code>docs/ARCHITECTURE.md</code> (ou générez le projet) pour afficher les diagrammes Mermaid.
                  </p>
                ) : (
                  mermaidBlocks.map((chart, idx) => <MermaidDiagram key={idx} chart={chart} />)
                )}
              </div>
            )}

            {tab === "diff" && (
              <div className="space-y-3">
                {diffs.length === 0 ? (
                  <p className="text-sm text-emerald-400">Aucune différence en attente : la documentation est synchronisée.</p>
                ) : (
                  diffs.map((d) => (
                    <div key={d.path} className="overflow-hidden rounded-lg border border-border">
                      <div className="bg-secondary/50 px-3 py-1.5 font-mono text-xs font-semibold">{d.path}</div>
                      <pre className="overflow-x-auto bg-background p-3 font-mono text-xs leading-relaxed">
                        {d.diff.split("\n").map((line, i) => {
                          const cls = line.startsWith("+")
                            ? "text-emerald-400"
                            : line.startsWith("-")
                              ? "text-rose-400"
                              : line.startsWith("@@")
                                ? "text-sky-400"
                                : "text-muted-foreground";
                          return (
                            <div key={i} className={cls}>
                              {line}
                            </div>
                          );
                        })}
                      </pre>
                    </div>
                  ))
                )}
              </div>
            )}

            {tab === "failures" && (
              <div className="space-y-5">
                {failedRuns.length > 0 && (
                  <div className="space-y-2">
                    <h4 className="flex items-center gap-2 text-sm font-semibold text-rose-400">
                      <ShieldAlert className="h-4 w-4" />
                      Exécutions en échec ({failedRuns.length})
                    </h4>
                    {failedRuns.map((r) => (
                      <div key={r.id} className="rounded-lg border border-destructive/40 bg-destructive/10 p-3 text-xs">
                        <div className="flex justify-between font-mono">
                          <span>Run {r.id.slice(0, 8)} · mode={r.mode} · {r.provider}</span>
                          <span>{new Date(r.started_at).toLocaleString()}</span>
                        </div>
                        <p className="mt-1 text-rose-200">{r.error_message || "Unknown failure"}</p>
                      </div>
                    ))}
                  </div>
                )}

                <div className="space-y-3">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <h4 className="text-sm font-semibold">Écarts Code ↔ Documentation ({filteredIssues.length})</h4>
                    <div className="flex gap-1.5">
                      {(["all", "error", "warning", "info"] as const).map((sev) => (
                        <Button
                          key={sev}
                          size="sm"
                          variant={sevFilter === sev ? "default" : "secondary"}
                          onClick={() => setSevFilter(sev)}
                        >
                          {sev === "all" ? t.filterAll : sev}
                        </Button>
                      ))}
                    </div>
                  </div>
                  {filteredIssues.length === 0 ? (
                    <p className="text-sm text-emerald-400">Aucune faille ou écart détecté pour ce filtre.</p>
                  ) : (
                    <div className="overflow-x-auto">
                      <table className="w-full text-xs">
                        <thead>
                          <tr className="border-b border-border text-left uppercase text-muted-foreground">
                            <th className="py-2 pr-3">Gravité</th>
                            <th className="py-2 pr-3">Catégorie</th>
                            <th className="py-2 pr-3">Cible</th>
                            <th className="py-2 pr-3">Fichier doc</th>
                            <th className="py-2">Détail</th>
                          </tr>
                        </thead>
                        <tbody>
                          {filteredIssues.map((issue) => (
                            <tr key={issue.id} className="border-b border-border/60">
                              <td className="py-2 pr-3">
                                <Badge variant={issue.severity === "error" ? "error" : issue.severity === "warning" ? "warning" : "info"}>
                                  {issue.severity}
                                </Badge>
                              </td>
                              <td className="py-2 pr-3 font-mono">{issue.category}</td>
                              <td className="py-2 pr-3 font-mono">{issue.target}</td>
                              <td className="py-2 pr-3 font-mono">{issue.doc_file || "—"}</td>
                              <td className="py-2">{issue.message}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  )}
                </div>
              </div>
            )}

            {tab === "history" && (
              <div className="space-y-6">
                <div className="space-y-2">
                  <h4 className="flex items-center gap-2 text-sm font-semibold">
                    <History className="h-4 w-4 text-primary" />
                    Historique des versions — {docDetail?.path || "aucun fichier"}
                  </h4>
                  {!docDetail || docDetail.versions.length === 0 ? (
                    <p className="text-xs text-muted-foreground">Aucune version enregistrée.</p>
                  ) : (
                    <table className="w-full text-xs">
                      <thead>
                        <tr className="border-b border-border text-left uppercase text-muted-foreground">
                          <th className="py-2 pr-3">Version</th>
                          <th className="py-2 pr-3">SHA-256</th>
                          <th className="py-2 pr-3">Date</th>
                          <th className="py-2">Action</th>
                        </tr>
                      </thead>
                      <tbody>
                        {docDetail.versions.map((ver) => (
                          <tr key={ver.id} className="border-b border-border/60">
                            <td className="py-2 pr-3"><Badge variant="outline">v{ver.version}</Badge></td>
                            <td className="py-2 pr-3 font-mono">{ver.sha256.slice(0, 12)}</td>
                            <td className="py-2 pr-3">{new Date(ver.created_at).toLocaleString()}</td>
                            <td className="py-2">
                              <Button
                                size="sm"
                                variant="secondary"
                                onClick={() => {
                                  handleLoadHistoricalVersion(ver.id);
                                  setTab("preview");
                                }}
                              >
                                Inspecter v{ver.version}
                              </Button>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  )}
                </div>

                <div className="space-y-2">
                  <h4 className="flex items-center gap-2 text-sm font-semibold">
                    <Clock className="h-4 w-4 text-primary" />
                    Historique des exécutions sur le projet ({runs.length})
                  </h4>
                  {runs.length === 0 ? (
                    <p className="text-xs text-muted-foreground">Aucune exécution enregistrée sur ce projet.</p>
                  ) : (
                    <div className="overflow-x-auto">
                      <table className="w-full text-xs">
                        <thead>
                          <tr className="border-b border-border text-left uppercase text-muted-foreground">
                            <th className="py-2 pr-3">Statut</th>
                            <th className="py-2 pr-3">Mode</th>
                            <th className="py-2 pr-3">Provider</th>
                            <th className="py-2 pr-3">Modules / Cache / LLM</th>
                            <th className="py-2 pr-3">Tokens</th>
                            <th className="py-2 pr-3">Erreur</th>
                            <th className="py-2">Date</th>
                          </tr>
                        </thead>
                        <tbody>
                          {runs.map((r) => (
                            <tr key={r.id} className="border-b border-border/60">
                              <td className="py-2 pr-3">
                                <Badge variant={r.status === "completed" ? "success" : r.status === "failed" ? "error" : "info"}>
                                  {r.status} ({r.progress}%)
                                </Badge>
                              </td>
                              <td className="py-2 pr-3 font-mono">{r.mode}</td>
                              <td className="py-2 pr-3">{r.provider}</td>
                              <td className="py-2 pr-3 font-mono">
                                {r.modules_processed} / {r.cache_hits} / {r.llm_calls}
                              </td>
                              <td className="py-2 pr-3">{r.tokens_used}</td>
                              <td className="py-2 pr-3 text-rose-400">{r.error_message || "—"}</td>
                              <td className="py-2">{new Date(r.started_at).toLocaleString()}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  )}
                </div>
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
