import { useCallback, useEffect, useState } from "react";
import {
  LayoutDashboard,
  FolderGit2,
  PlayCircle,
  BookOpen,
  AlertTriangle,
  FlaskConical,
  Settings,
  Search,
} from "lucide-react";
import { api, Project } from "@/lib/api";
import { TRANSLATIONS, UiLang } from "@/lib/i18n";
import { Badge } from "@/components/ui/badge";
import { CommandPalette } from "@/components/CommandPalette";
import { DashboardPage } from "@/pages/DashboardPage";
import { ProjectsPage } from "@/pages/ProjectsPage";
import { GeneratePage } from "@/pages/GeneratePage";
import { DocsPage } from "@/pages/DocsPage";
import { DriftPage } from "@/pages/DriftPage";
import { EvalPage } from "@/pages/EvalPage";
import { SettingsPage } from "@/pages/SettingsPage";

export type PageKey = "dashboard" | "projects" | "generate" | "docs" | "drift" | "eval" | "settings";

export function App() {
  const [page, setPage] = useState<PageKey>("dashboard");
  const [lang, setLang] = useState<UiLang>("fr");
  const [dark, setDark] = useState(true);
  const [paletteOpen, setPaletteOpen] = useState(false);
  const [projects, setProjects] = useState<Project[]>([]);
  const [activeProjectId, setActiveProjectId] = useState<string | null>(null);

  const t = TRANSLATIONS[lang];

  const refreshProjects = useCallback(async () => {
    try {
      const list = await api.listProjects();
      setProjects(list);
      setActiveProjectId((prev) => prev || (list[0]?.id ?? null));
    } catch {
      // handled per page
    }
  }, []);

  useEffect(() => {
    refreshProjects();
  }, [refreshProjects]);

  useEffect(() => {
    const root = document.documentElement;
    if (dark) root.classList.add("dark");
    else root.classList.remove("dark");
  }, [dark]);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setPaletteOpen((v) => !v);
      } else if (e.key === "Escape") {
        setPaletteOpen(false);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  const activeProject = projects.find((p) => p.id === activeProjectId) || null;

  const navItems: Array<{ key: PageKey; label: string; icon: typeof LayoutDashboard }> = [
    { key: "dashboard", label: t.navDashboard, icon: LayoutDashboard },
    { key: "projects", label: t.navProjects, icon: FolderGit2 },
    { key: "generate", label: t.navGenerate, icon: PlayCircle },
    { key: "docs", label: t.navDocs, icon: BookOpen },
    { key: "drift", label: t.navDrift, icon: AlertTriangle },
    { key: "eval", label: t.navEval, icon: FlaskConical },
    { key: "settings", label: t.navSettings, icon: Settings },
  ];

  return (
    <div className="flex min-h-screen bg-background text-foreground">
      <aside className="flex w-64 shrink-0 flex-col border-r border-border bg-card p-4">
        <div className="mb-6 flex items-center gap-3">
          <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-primary font-bold text-primary-foreground">
            D
          </div>
          <div>
            <div className="font-bold leading-tight">{t.appTitle}</div>
            <div className="text-[11px] text-muted-foreground">v0.1.0</div>
          </div>
        </div>

        <nav className="space-y-1">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = page === item.key;
            return (
              <button
                key={item.key}
                onClick={() => setPage(item.key)}
                className={`flex w-full items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition ${
                  active ? "bg-primary/15 text-primary" : "text-muted-foreground hover:bg-secondary hover:text-foreground"
                }`}
              >
                <Icon className="h-4 w-4" />
                {item.label}
              </button>
            );
          })}
        </nav>

        <div className="mt-auto border-t border-border pt-4 text-xs">
          <div className="text-muted-foreground">{t.activeProject}</div>
          <div className="mt-1 font-semibold truncate">{activeProject ? activeProject.name : t.noProjectSelected}</div>
          {activeProject && (
            <div className="mt-1 flex gap-1">
              <Badge variant="outline">{activeProject.provider}</Badge>
              <Badge variant="outline">{activeProject.language}</Badge>
            </div>
          )}
        </div>
      </aside>

      <main className="flex-1 p-6 lg:p-8">
        <header className="mb-6 flex flex-wrap items-center justify-between gap-4 border-b border-border pb-4">
          <div>
            <h1 className="text-2xl font-bold tracking-tight">{navItems.find((n) => n.key === page)?.label}</h1>
            <p className="text-sm text-muted-foreground">{t.appSubtitle}</p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <button
              onClick={() => setPaletteOpen(true)}
              className="flex items-center gap-2 rounded-lg border border-border bg-card px-3 py-1.5 text-xs text-muted-foreground hover:border-primary/50 hover:text-foreground transition"
            >
              <Search className="h-3.5 w-3.5" />
              <span>{t.quickJump}</span>
            </button>
            {projects.length > 0 && (
              <div className="flex items-center gap-2 rounded-lg border border-border bg-card px-3 py-1.5">
                <span className="text-xs font-medium text-muted-foreground">{t.activeProject}:</span>
                <select
                  aria-label={t.activeProject}
                  value={activeProjectId ?? ""}
                  onChange={(e) => setActiveProjectId(e.target.value)}
                  className="h-8 rounded-md border border-input bg-background px-2.5 text-sm font-medium text-foreground"
                >
                  {projects.map((p) => (
                    <option key={p.id} value={p.id}>
                      {p.name} ({p.provider})
                    </option>
                  ))}
                </select>
              </div>
            )}
          </div>
        </header>

        {page === "dashboard" && <DashboardPage t={t} project={activeProject} />}
        {page === "projects" && (
          <ProjectsPage
            t={t}
            projects={projects}
            activeProjectId={activeProjectId}
            onSelectProject={setActiveProjectId}
            onRefresh={refreshProjects}
          />
        )}
        {page === "generate" && <GeneratePage t={t} project={activeProject} />}
        {page === "docs" && <DocsPage t={t} project={activeProject} />}
        {page === "drift" && <DriftPage t={t} project={activeProject} />}
        {page === "eval" && <EvalPage t={t} project={activeProject} />}
        {page === "settings" && (
          <SettingsPage
            t={t}
            lang={lang}
            onChangeLang={setLang}
            dark={dark}
            onToggleDark={() => setDark((d) => !d)}
            project={activeProject}
            onProjectUpdated={refreshProjects}
          />
        )}
      </main>
      <CommandPalette
        open={paletteOpen}
        onClose={() => setPaletteOpen(false)}
        pages={navItems.map((n) => ({ key: n.key, label: n.label }))}
        projects={projects}
        onSelectPage={(k) => setPage(k as PageKey)}
        onSelectProject={(id) => setActiveProjectId(id)}
      />
    </div>
  );
}

export default App;
