import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import App from "@/App";

describe("DocAgent Studio Frontend", () => {
  beforeEach(() => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url: RequestInfo | URL) => {
        const s = String(url);
        if (s.endsWith("/dashboard")) {
          return new Response(
            JSON.stringify({
              projects_count: 2,
              runs_count: 4,
              documents_count: 12,
              open_drift_errors: 1,
              latest_eval: null,
              recent_runs: [],
            }),
            { status: 200 }
          );
        }
        if (s.endsWith("/projects")) {
          return new Response(
            JSON.stringify([
              {
                id: "p1",
                name: "FastAPI Shop",
                root_path: "/repo/shop",
                description: "",
                language: "fr",
                provider: "gemini",
                model: null,
                created_at: "2026-12-06T00:00:00Z",
                updated_at: "2026-12-06T00:00:00Z",
              },
            ]),
            { status: 200 }
          );
        }
        if (s.endsWith("/providers")) {
          return new Response(
            JSON.stringify([
              { name: "gemini", default_model: "gemini-2.5-flash", env_var: "GEMINI_API_KEY", configured: false },
              { name: "mock", default_model: "mock-deterministic", env_var: null, configured: true },
            ]),
            { status: 200 }
          );
        }
        if (s.endsWith("/eval")) {
          return new Response(JSON.stringify([]), { status: 200 });
        }
        return new Response(JSON.stringify({}), { status: 200 });
      })
    );
  });

  it("renders dashboard KPIs and navigates between pages + FR/EN", async () => {
    render(<App />);

    await waitFor(() => {
      expect(screen.getByText("12")).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole("button", { name: /Paramètres/i }));
    await waitFor(() => {
      expect(screen.getByText(/Fournisseurs LLM côté serveur/i)).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole("button", { name: "EN" }));
    expect(screen.getByText(/Server-side LLM providers/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: /Projects/i }));
    expect(screen.getByText(/Register a project/i)).toBeInTheDocument();
  });
});
