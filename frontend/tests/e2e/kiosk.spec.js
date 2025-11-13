import { test, expect } from '@playwright/test';

test.describe('Kiosk Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('http://localhost:3000/kiosk');
  });

  test('should display welcome screen', async ({ page }) => {
    await expect(page.locator('h1')).toContainText('Welcome');
    await expect(page.locator('text=New Visitor')).toBeVisible();
    await expect(page.locator('text=Pre-registered')).toBeVisible();
    await expect(page.locator('text=Scan QR Code')).toBeVisible();
  });

  test('should navigate to new visitor form', async ({ page }) => {
    await page.click('text=New Visitor');
    await expect(page).toHaveURL(/.*kiosk\/new/);
    await expect(page.locator('text=New Visitor Registration')).toBeVisible();
  });

  test('should fill and submit new visitor form', async ({ page }) => {
    await page.goto('http://localhost:3000/kiosk/new');
    
    await page.fill('input[name="first_name"]', 'John');
    await page.fill('input[name="last_name"]', 'Doe');
    await page.fill('input[name="email"]', 'john@example.com');
    await page.fill('textarea[name="purpose"]', 'Business meeting');
    
    // Mock API response
    await page.route('**/api/visits/', route => {
      route.fulfill({
        status: 201,
        body: JSON.stringify({ id: '123', status: 'pending' }),
      });
    });
    
    await page.click('button[type="submit"]');
    // Should redirect or show success message
  });
});

test.describe('QR Scanner', () => {
  test('should display QR scanner page', async ({ page }) => {
    await page.goto('http://localhost:3000/kiosk/qr');
    await expect(page.locator('text=Scan QR Code')).toBeVisible();
  });
});

