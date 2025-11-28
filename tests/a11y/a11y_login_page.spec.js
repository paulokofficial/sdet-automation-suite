import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('WCAG Audit – Sontix Login Page', async ({ page }) => {

  // 1. Wejście na stronę logowania
  await page.goto('https://sontixmanager.com/index.html', {
    waitUntil: 'domcontentloaded'
  });

  // 2. Czekamy aż logo / formularz będzie w DOM
  await page.waitForSelector("body");

  // 3. Uruchamiamy skaner AXE
  const results = await new AxeBuilder({ page })
    .include('body')
    .withTags(['wcag2a', 'wcag2aa'])
    .analyze();

  console.log("=== A11y Violations ===");
  console.log(results.violations);

  // 4. Oczekujemy rozsądnej liczby błędów
  expect(results.violations.length).toBeLessThanOrEqual(20);
});
