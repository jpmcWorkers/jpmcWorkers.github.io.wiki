# How to Write a Test

**Type:** How-to Guide  
**Audience:** Developers  
**Goal:** Write a new Playwright test for the website

## Quick Steps

1. Create a test file in `tests/`
2. Import test utilities
3. Write test cases
4. Run the test
5. Debug and fix issues

## Test File Structure

Create a new test file: `tests/your-feature.spec.js` (or `.ts` for TypeScript)

```javascript
import { test, expect } from '@playwright/test';

test('describes what the test does', async ({ page }) => {
  // Test code here
});
```

## Writing Your First Test

### Step 1: Navigate to a Page

```javascript
test('homepage loads', async ({ page }) => {
  await page.goto('http://localhost:4321/');
});
```

### Step 2: Make Assertions

```javascript
test('homepage has correct title', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check page title
  await expect(page).toHaveTitle(/JPMC Workers Alliance/);
  
  // Check heading exists
  const heading = page.getByRole('heading', { name: /JPMC.*WORKERS.*ALLIANCE/i });
  await expect(heading).toBeVisible();
});
```

## Common Test Patterns

### Testing Navigation

```javascript
test('user can navigate to newsletters', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Click navigation link
  await page.getByRole('link', { name: 'Events & News' }).click();
  
  // Verify navigation
  await expect(page).toHaveURL(/\/news/);
  await expect(page.getByRole('heading', { name: /News/i })).toBeVisible();
});
```

### Testing Links

```javascript
test('all footer links work', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Get all footer links
  const footer = page.getByRole('contentinfo');
  const links = footer.getByRole('link');
  const count = await links.count();
  
  // Test each link
  for (let i = 0; i < count; i++) {
    const link = links.nth(i);
    const href = await link.getAttribute('href');
    
    // Skip external links or test them separately
    if (href?.startsWith('http')) continue;
    
    // Click and verify
    await link.click();
    await expect(page).not.toHaveURL(/404/);
    await page.goBack();
  }
});
```

### Testing Content Rendering

```javascript
test('newsletter page displays content', async ({ page }) => {
  await page.goto('http://localhost:4321/news');
  
  // Check main heading
  await expect(page.getByRole('heading', { name: /News/i })).toBeVisible();
  
  // Check newsletter cards exist
  const cards = page.locator('article, .card, [class*="newsletter"]');
  const count = await cards.count();
  expect(count).toBeGreaterThan(0);
  
  // Check first card has required elements
  const firstCard = cards.first();
  await expect(firstCard.getByRole('heading')).toBeVisible();
});
```

### Testing Accessibility

```javascript
test('page has proper accessibility structure', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check for main landmarks
  await expect(page.getByRole('banner')).toBeVisible();
  await expect(page.getByRole('main')).toBeVisible();
  await expect(page.getByRole('contentinfo')).toBeVisible();
  
  // Check heading hierarchy
  const h1 = page.getByRole('heading', { level: 1 });
  await expect(h1).toBeVisible();
  
  // Check images have alt text
  const images = page.locator('img');
  const count = await images.count();
  for (let i = 0; i < count; i++) {
    const img = images.nth(i);
    const alt = await img.getAttribute('alt');
    expect(alt).not.toBeNull();
  }
});
```

### Testing Responsive Design

```javascript
test('mobile menu works', async ({ page, isMobile }) => {
  test.skip(!isMobile, 'Mobile-only test');
  
  await page.goto('http://localhost:4321/');
  
  // Menu should be hidden initially
  const menu = page.getByTestId('mobile-menu');
  await expect(menu).not.toBeVisible();
  
  // Click hamburger button
  await page.getByRole('button', { name: 'Toggle navigation menu' }).click();
  
  // Menu should now be visible
  await expect(menu).toBeVisible();
});
```

### Testing Forms

```javascript
test('contact form validation', async ({ page }) => {
  await page.goto('http://localhost:4321/contact');
  
  // Try to submit empty form
  await page.getByRole('button', { name: /submit/i }).click();
  
  // Check for validation errors
  await expect(page.getByText(/required/i).first()).toBeVisible();
  
  // Fill in fields
  await page.getByLabel(/name/i).fill('Test User');
  await page.getByLabel(/email/i).fill('test@example.com');
  await page.getByLabel(/message/i).fill('Test message');
  
  // Submit
  await page.getByRole('button', { name: /submit/i }).click();
  
  // Check for success message
  await expect(page.getByText(/thank you/i)).toBeVisible();
});
```

## Using Test Groups

Organize related tests:

```javascript
test.describe('Newsletter Page', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('http://localhost:4321/news');
  });
  
  test('displays newsletters', async ({ page }) => {
    const cards = page.locator('article');
    await expect(cards.first()).toBeVisible();
  });
  
  test('newsletter links work', async ({ page }) => {
    const firstLink = page.locator('article a').first();
    await firstLink.click();
    await expect(page).not.toHaveURL(/\/news$/);
  });
});
```

## Waiting for Elements

Always wait for elements to be ready:

```javascript
// ✅ Good - explicit wait
await expect(page.getByText('Loading complete')).toBeVisible();

// ✅ Good - wait for navigation
await page.waitForURL('**/success');

// ✅ Good - wait for load state
await page.waitForLoadState('networkidle');

// ❌ Avoid - arbitrary timeout
await page.waitForTimeout(1000);
```

## Using Locators

### Semantic Locators (Preferred)

```javascript
// By role
page.getByRole('button', { name: 'Submit' })
page.getByRole('heading', { name: 'Title' })
page.getByRole('link', { name: 'About' })

// By label
page.getByLabel('Email')
page.getByLabel('Password')

// By text
page.getByText('Welcome')
page.getByText(/regex pattern/i)

// By test ID
page.getByTestId('mobile-menu')
```

### CSS Selectors (When Needed)

```javascript
// Use sparingly, prefer semantic locators
page.locator('.card')
page.locator('#header')
page.locator('[data-testid="menu"]')
```

## Handling Async Operations

```javascript
test('waits for dynamic content', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Wait for network request
  await page.waitForResponse(response => 
    response.url().includes('/api/newsletters') && response.status() === 200
  );
  
  // Now content should be loaded
  await expect(page.getByText('Newsletters')).toBeVisible();
});
```

## Taking Screenshots

```javascript
test('captures page screenshot', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Full page screenshot
  await page.screenshot({ 
    path: 'screenshots/homepage.png',
    fullPage: true 
  });
  
  // Element screenshot
  const header = page.getByRole('banner');
  await header.screenshot({ path: 'screenshots/header.png' });
});
```

## Testing Multiple Browsers

Tests automatically run in multiple browsers (configured in `playwright.config.js`):

- Chromium
- Firefox
- WebKit
- Mobile Chrome
- Mobile Safari

To test in a specific browser:

```bash
npx playwright test --project=chromium
npx playwright test --project=firefox
```

## Best Practices

### 1. Use Descriptive Test Names

```javascript
// ✅ Good
test('newsletter page displays all newsletters in chronological order')

// ❌ Bad
test('test newsletters')
```

### 2. Keep Tests Independent

Each test should work on its own:

```javascript
// ✅ Good - each test navigates
test('test 1', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  // ...
});

test('test 2', async ({ page }) => {
  await page.goto('http://localhost:4321/news');
  // ...
});

// ❌ Bad - depends on previous test
test('test 2', async ({ page }) => {
  // Assumes we're already on a page
  // ...
});
```

### 3. Use beforeEach for Setup

```javascript
test.describe('Newsletter Tests', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('http://localhost:4321/news');
  });
  
  // Tests can assume we're on the newsletter page
});
```

### 4. Test User Flows

Test what users actually do:

```javascript
test('user can read a newsletter', async ({ page }) => {
  // Navigate
  await page.goto('http://localhost:4321/');
  
  // Click link
  await page.getByRole('link', { name: 'Events & News' }).click();
  
  // Select newsletter
  await page.getByRole('link', { name: /December 2025/i }).click();
  
  // Verify content
  await expect(page.getByRole('article')).toBeVisible();
  await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
});
```

## Running Your Test

```bash
# Run all tests
npm run test

# Run specific test file
npm run test tests/your-feature.spec.js

# Run in UI mode (recommended for development)
npm run test:ui

# Run with visible browser
npm run test:headed
```

## Debugging Your Test

### Use UI Mode

```bash
npm run test:ui
```

This opens an interactive interface where you can:
- See tests running in real-time
- Step through tests line by line
- Inspect the page at any point
- See what selectors match

### Add Pause

```javascript
test('debug test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await page.pause(); // Pauses here for inspection
});
```

### Console Logging

```javascript
test('debug test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  console.log('Page title:', await page.title());
  console.log('Current URL:', page.url());
  
  const links = await page.$$eval('a', links => 
    links.map(link => ({ text: link.textContent, href: link.href }))
  );
  console.log('All links:', links);
});
```

## Common Issues

### Element Not Found

**Error:** `Timeout waiting for selector`

**Solutions:**
- Check selector is correct
- Verify element exists on page
- Add explicit wait: `await expect(...).toBeVisible()`
- Use `page.pause()` to inspect

### Test is Flaky

**Issue:** Test sometimes passes, sometimes fails

**Solutions:**
- Add explicit waits instead of timeouts
- Use `page.waitForLoadState('networkidle')`
- Check for race conditions
- Increase timeout if needed: `test.setTimeout(10000)`

### Site Not Running

**Error:** `net::ERR_CONNECTION_REFUSED`

**Solution:** The test config should auto-start the preview server. If not:
```bash
npm run build
npm run preview
# Then in another terminal:
npm run test
```

## Related Documentation

- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Tutorial-Dev-06-Testing-Basics)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/How-to-Dev-Run-Tests)
- [How to Debug Test Failures](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/How-to-Dev-Debug-Test-Failures)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Reference-Dev-Testing)
- [Playwright API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Reference-Dev-Playwright-API)

