import { FormEvent, useState } from "react";
import { Trash2, CheckCircle2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { api, Project } from "@/lib/api";

interface Props {
  t: Record<string, string>;
  projects: Project[];
  activeProjectId: string | null;
  onSelectProject: (id: string) => void;
  onRefresh: () => Promise<void>;
}

export function ProjectsPage({ t, projects, activeProjectId, onSelectProject, onRefresh }: Props) {
  const [name, setName] = useState("");
  const [rootPath, setRootPath] = useState("");
  const [language, setLanguage] = useState<"fr" | "en">("fr");
  const [provider, setProvider] = useState("mock");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleCreate(e: FormEvent) {
    e.preventDefault();
    setSubmitting(true);
    setError(null);
    try {
      const created = await api.createProject({ name, root_path: rootPath, language, provider });
      setName("");
      setRootPath("");
      await onRefresh();
      onSelectProject(created.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setSubmitting(false);
    }
  }

  async function handleDelete(id: string) {
    setError(null);
    try {
      await api.deleteProject(id);
      await onRefresh();
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>{t.registerProject}</CardTitle>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleCreate} className="grid gap-3 md:grid-cols-5">
            <Input placeholder={t.projectName} value={name} onChange={(e) => setName(e.target.value)} required />
            <Input placeholder={t.rootPath} value={rootPath} onChange={(e) => setRootPath(e.target.value)} required className="md:col-span-2" />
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
            <div className="flex gap-2">
              <select
                aria-label={t.language}
                value={language}
                onChange={(e) => setLanguage(e.target.value as "fr" | "en")}
                className="h-9 rounded-md border border-input bg-background px-3 text-sm"
              >
                <option value="fr">fr</option>
                <option value="en">en</option>
              </select>
              <Button type="submit" disabled={submitting}>{t.create}</Button>
            </div>
          </form>
          {error && <p className="mt-3 text-sm text-destructive">{t.errorPrefix}: {error}</p>}
        </CardContent>
      </Card>

      <div className="grid gap-4 md:grid-cols-2">
        {projects.map((p) => {
          const isActive = p.id === activeProjectId;
          return (
            <Card key={p.id} className={isActive ? "border-primary" : ""}>
              <CardHeader className="flex flex-row items-start justify-between">
                <div>
                  <CardTitle className="flex items-center gap-2">
                    {p.name}
                    {isActive && <Badge variant="success">{t.selected}</Badge>}
                  </CardTitle>
                  <p className="mt-1 font-mono text-xs text-muted-foreground break-all">{p.root_path}</p>
                </div>
                <div className="flex gap-2">
                  <Button size="sm" variant={isActive ? "secondary" : "default"} onClick={() => onSelectProject(p.id)}>
                    <CheckCircle2 className="h-3.5 w-3.5" />
                    {isActive ? t.selected : t.select}
                  </Button>
                  <Button size="sm" variant="destructive" onClick={() => handleDelete(p.id)} aria-label={t.delete}>
                    <Trash2 className="h-3.5 w-3.5" />
                  </Button>
                </div>
              </CardHeader>
              <CardContent className="flex gap-2 text-xs">
                <Badge variant="outline">provider: {p.provider}</Badge>
                <Badge variant="outline">lang: {p.language}</Badge>
              </CardContent>
            </Card>
          );
        })}
      </div>
    </div>
  );
}
