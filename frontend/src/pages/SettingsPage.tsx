import { useEffect, useState } from "react";
import { Moon, Sun } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { api, Project, ProviderInfo } from "@/lib/api";
import { UiLang } from "@/lib/i18n";

interface Props {
  t: Record<string, string>;
  lang: UiLang;
  onChangeLang: (lang: UiLang) => void;
  dark: boolean;
  onToggleDark: () => void;
  project: Project | null;
  onProjectUpdated: () => Promise<void>;
}

export function SettingsPage({
  t,
  lang,
  onChangeLang,
  dark,
  onToggleDark,
  project,
  onProjectUpdated,
}: Props) {
  const [providers, setProviders] = useState<ProviderInfo[]>([]);
  const [selectedProvider, setSelectedProvider] = useState(project?.provider || "gemini");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api
      .getProviders()
      .then(setProviders)
      .catch((err) => setError(err instanceof Error ? err.message : String(err)));
  }, []);

  useEffect(() => {
    if (project) setSelectedProvider(project.provider);
  }, [project]);

  async function saveProjectProvider(newProv: string) {
    setSelectedProvider(newProv as Project["provider"]);
    if (!project) return;
    try {
      await api.updateProject(project.id, { provider: newProv as Project["provider"] });
      await onProjectUpdated();
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader><CardTitle>{t.navSettings}</CardTitle></CardHeader>
        <CardContent className="space-y-4">
          <div className="flex items-center justify-between">
            <span className="text-sm font-medium">{t.darkMode}</span>
            <Button variant="secondary" size="sm" onClick={onToggleDark}>
              {dark ? <Moon className="h-4 w-4" /> : <Sun className="h-4 w-4" />}
              {dark ? "Dark" : "Light"}
            </Button>
          </div>

          <div className="flex items-center justify-between">
            <span className="text-sm font-medium">{t.uiLanguage}</span>
            <div className="flex gap-2">
              <Button size="sm" variant={lang === "fr" ? "default" : "secondary"} onClick={() => onChangeLang("fr")}>FR</Button>
              <Button size="sm" variant={lang === "en" ? "default" : "secondary"} onClick={() => onChangeLang("en")}>EN</Button>
            </div>
          </div>

          {project && (
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium">{t.provider} ({project.name})</span>
              <select
                aria-label={t.provider}
                value={selectedProvider}
                onChange={(e) => saveProjectProvider(e.target.value)}
                className="h-9 rounded-md border border-input bg-background px-3 text-sm"
              >
                {providers.map((p) => (
                  <option key={p.name} value={p.name}>{p.name} ({p.default_model})</option>
                ))}
              </select>
            </div>
          )}
          {error && <p className="text-sm text-destructive">{t.errorPrefix}: {error}</p>}
        </CardContent>
      </Card>

      <Card>
        <CardHeader><CardTitle>{t.serverProviders}</CardTitle></CardHeader>
        <CardContent className="space-y-2">
          {providers.map((p) => (
            <div key={p.name} className="flex items-center justify-between rounded-lg border border-border p-3 text-sm">
              <div>
                <strong className="uppercase">{p.name}</strong>
                <span className="ml-2 font-mono text-xs text-muted-foreground">{p.default_model}</span>
                {p.env_var && <span className="ml-2 font-mono text-xs text-muted-foreground">({p.env_var})</span>}
              </div>
              <Badge variant={p.configured ? "success" : "warning"}>
                {p.configured ? t.configured : t.notConfigured}
              </Badge>
            </div>
          ))}
        </CardContent>
      </Card>
    </div>
  );
}
