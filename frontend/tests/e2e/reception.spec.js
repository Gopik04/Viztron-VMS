import { test, expect } from '@playwright/test';

test.describe('Reception Dashboard', () => {
  test.beforeEach(async ({ page }) => {
    // Login as receptionist
    await page.goto('http://localhost:3000/login');
    await page.fill('input[name="username"]', 'receptionist');
    await page.fill('input[name="password"]', 'testpass123');
    
    // Mock login API
    await page.route('**/api/auth/users/login/', route => {
      route.fulfill({
        status: 200,
        body: JSON.stringify({
          access: 'mock-token',
          refresh: 'mock-refresh',
          user: { id: 1, username: 'receptionist', role: 'receptionist' },
        }),
      });
    });
    
    await page.click('button[type="submit"]');
    await page.waitForURL(/.*reception/);
  });

  test('should display reception dashboard', async ({ page }) => {
    await expect(page.locator('h1')).toContainText('Reception Dashboard');
    await expect(page.locator('text=Visit Queue')).toBeVisible();
  });

  test('should approve a visit', async ({ page }) => {
    // Mock queue API
    await page.route('**/api/visits/queue/', route => {
      route.fulfill({
        status: 200,
        body: JSON.stringify([
          {
            id: '123',
            visitor: { first_name: 'John', last_name: 'Doe' },
            purpose: 'Meeting',
            status: 'pending',
            status_display: 'Pending Approval',
          },
        ]),
      });
    });
    
    // Mock approve API
    await page.route('**/api/visits/123/approve/', route => {
      route.fulfill({
        status: 200,
        body: JSON.stringify({ id: '123', status: 'approved' }),
      });
    });
    
    await page.reload();
    await page.click('text=Approve');
    // Should update queue
  });
});

