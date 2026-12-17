import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Self-healing: AI-ийн санал болгосон (demo-v2.html DOM-д зориулсан) локатортой тест
test(`self-healing локатор — ${DEMO}`, async ({ page }) => {
  test.skip(DEMO !== 'demo-v2.html', 'demo-v2.html дээрх эвдэрсэн локаторыг нөхөх тест');
  await page.goto(pageUrl(DEMO));
  await page.locator('form.auth-form button[type="submit"].btn-primary').click();
});

// Семантик локатор: getByRole('button', { name: 'Нэвтрэх' })
test(`семантик локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
