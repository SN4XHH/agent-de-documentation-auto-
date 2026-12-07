import { useEffect, useId, useState } from "react";
import mermaid from "mermaid";

export function MermaidDiagram({ chart }: { chart: string }) {
  const id = useId().replace(/:/g, "");
  const [svg, setSvg] = useState<string>("");
  const [failed, setFailed] = useState<boolean>(false);

  useEffect(() => {
    let active = true;
    setFailed(false);
    mermaid.initialize({ startOnLoad: false, theme: "dark", securityLevel: "loose" });
    mermaid
      .render(`mermaid_${id}`, chart)
      .then((res) => {
        if (active) setSvg(res.svg);
      })
      .catch(() => {
        if (active) setFailed(true);
      });
    return () => {
      active = false;
    };
  }, [chart, id]);

  if (failed || !svg) {
    return (
      <pre className="overflow-x-auto rounded-lg border border-border bg-background p-4 text-xs font-mono">
        {chart}
      </pre>
    );
  }
  return (
    <div
      className="overflow-x-auto rounded-lg border border-border bg-background p-4"
      dangerouslySetInnerHTML={{ __html: svg }}
    />
  );
}
