import { useEffect, useState } from "react";
import { Search } from "lucide-react";
import { Project } from "@/lib/api";

interface CommandPaletteProps {
  open: boolean;
  onClose: () => void;
  pages: Array<{ key: string; label: string }>;
  projects: Project[];
  onSelectPage: (key: string) => void;
  onSelectProject: (id: string) => void;
}

export function CommandPalette({
  open,
  onClose,
  pages,
  projects,
  onSelectPage,
  onSelectProject,
}: CommandPaletteProps) {
  const [query, setQuery] = useState("");

  useEffect(() => {
    if (!open) setQuery("");
  }, [open]);

  if (!open) return null;

  const q = query.trim().toLowerCase();
  const filteredPages = pages.filter((p) => !q || p.label.toLowerCase().includes(q));
  const filteredProjects = projects.filter(
    (p) => !q || p.name.toLowerCase().includes(q) || p.root_path.toLowerCase().includes(q)
  );

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center bg-black/60 pt-24 backdrop-blur-sm"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg overflow-hidden rounded-2xl border border-border bg-card shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center gap-2 border-b border-border px-4 py-3">
          <Search className="h-4 w-4 text-muted-foreground" />
          <input
            autoFocus
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Aller à une page ou changer de projet..."
            className="w-full bg-transparent text-sm outline-none placeholder:text-muted-foreground"
          />
          <kbd className="rounded border border-border px-1.5 py-0.5 text-[10px] text-muted-foreground">ESC</kbd>
        </div>
        <div className="max-h-80 overflow-y-auto p-2 space-y-3">
          {filteredPages.length > 0 && (
            <div>
              <div className="px-2 py-1 text-[10px] font-semibold uppercase tracking-wider text-muted-foreground">
                Navigation
              </div>
              {filteredPages.map((pg) => (
                <button
                  key={pg.key}
                  onClick={() => {
                    onSelectPage(pg.key);
                    onClose();
                  }}
                  className="flex w-full items-center justify-between rounded-lg px-3 py-2 text-left text-sm hover:bg-primary/15 hover:text-primary"
                >
                  <span>{pg.label}</span>
                  <span className="text-xs text-muted-foreground">Page</span>
                </button>
              ))}
            </div>
          )}
          {filteredProjects.length > 0 && (
            <div>
              <div className="px-2 py-1 text-[10px] font-semibold uppercase tracking-wider text-muted-foreground">
                Projets
              </div>
              {filteredProjects.map((proj) => (
                <button
                  key={proj.id}
                  onClick={() => {
                    onSelectProject(proj.id);
                    onClose();
                  }}
                  className="flex w-full items-center justify-between rounded-lg px-3 py-2 text-left text-sm hover:bg-primary/15 hover:text-primary"
                >
                  <span className="font-medium">{proj.name}</span>
                  <span className="text-xs font-mono text-muted-foreground">{proj.provider}</span>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
