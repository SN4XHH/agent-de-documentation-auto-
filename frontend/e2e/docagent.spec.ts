import { expect, test } from "@playwright/test";

test("full user journey across dashboard, projects, eval, and settings", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Dashboard" })).toBeVisible();

  await page.getByRole("button", { name: "Évaluation" }).click();
  await page.getByRole("button", { name: /Lancer l'évaluation/i }).click();
  await expect(page.getByText("100.0%").first()).toBeVisible({ timeout: 30_000 });

  await page.getByRole("button", { name: "Paramètres" }).click();
  await page.getByRole("button", { name: "EN", exact: true }).click();
  await expect(page.getByText("Server-side LLM providers")).toBeVisible();
});
