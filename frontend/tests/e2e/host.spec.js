import { test, expect } from '@playwright/test';

test.describe('Host Portal', () => {
  test.beforeEach(async ({ page }) => {
    // Login as host
    await page.goto('http://localhost:3000/login');
    await page.fill('input[name="username"]', 'host');
    await page.fill('input[name="password"]', 'testpass123');
    
    // Mock login API
    await page.route('**/api/auth/users/login/', route => {
      route.fulfill({
        status: 200,
        body: JSON.stringify({
          access: 'mock-token',
          refresh: 'mock-refresh',
          user: { id: 1, username: 'host', role: 'host' },
        }),
      });
    });
    
    await page.click('button[type="submit"]');
    await page.waitForURL(/.*host/);
  });

  test('should display host portal', async ({ page }) => {
    await expect(page.locator('h1')).toContainText('Host Portal');
    await expect(page.locator('text=Pending Approvals')).toBeVisible();
  });

  test('should approve a pending visit', async ({ page }) => {
    // Mock visits API
    await page.route('**/api/visits/', route => {
      route.fulfill({
        status: 200,
        body: JSON.stringify({
          results: [
            {
              id: '123',
              visitor: { first_name: 'Jane', last_name: 'Smith' },
              purpose: 'Interview',
              status: 'pending',
              status_display: 'Pending Approval',
            },
          ],
        }),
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
    // Should update visit status
  });
});

