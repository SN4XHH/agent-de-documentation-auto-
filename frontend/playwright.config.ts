import path from "path";
import { fileURLToPath } from "url";
import { defineConfig } from "@playwright/test";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..");
const pythonBin = path.join(repoRoot, ".venv", "Scripts", "python.exe");

export default defineConfig({
  testDir: "./e2e",
  timeout: 60_000,
  use: {
    baseURL: "http://127.0.0.1:5175",
    headless: true,
  },
  webServer: [
    {
      command: `"${pythonBin}" -m uvicorn backend.main:app --host 127.0.0.1 --port 8011`,
      cwd: repoRoot,
      port: 8011,
      reuseExistingServer: false,
      timeout: 30_000,
    },
    {
      command: "npm run dev -- --host 127.0.0.1 --port 5175",
      cwd: __dirname,
      port: 5175,
      reuseExistingServer: false,
      timeout: 30_000,
      env: {
        VITE_PROXY_TARGET: "http://127.0.0.1:8011",
      },
    },
  ],
});
