import { test, expect } from '@playwright/test';

test('XSS Injection Test – Sontix Manager', async ({ page }) => {

  // Wchodzimy na stronę logowania
  await page.goto('https://sontixmanager.com/index.html', {
    waitUntil: 'domcontentloaded'
  });

  // XSS Payload (bezpieczny, niegroźny)
  const xssPayload = `<img src=x onerror=alert('XSS')>`;

  // Wstawiamy payload do email field
  await page.waitForSelector('#email');
  await page.fill('#email', xssPayload);

  // Submit
  await page.click('#login-btn');

  // Czekamy chwilę aby DOM zdążył przetworzyć payload
  await page.waitForTimeout(2000);

  // Wykrywamy, czy strona zrenderowała JS (czy onerror się wykonał)
  const alertDetected = await page.evaluate(() => {
    return document.body.innerHTML.includes("XSS") ||
           document.body.innerHTML.includes("onerror");
  });

  // Jeżeli alertDetected === true → strona ma XSS podatność
  expect(alertDetected).toBeFalsy();
});
