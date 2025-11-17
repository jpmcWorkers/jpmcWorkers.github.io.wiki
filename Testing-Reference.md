# Testing Reference

**Type:** Reference  
**Audience:** Developers

## Test Framework

**Playwright** - End-to-end testing framework that runs tests in real browsers.

## Test Files

- `tests/link-validation.spec.js` - Link validation and navigation structure tests
- `tests/visuals.spec.ts` - Visual regression tests (currently skipped)
- `tests/comprehensive-link-crawler.spec.js` - Comprehensive link crawling tests

## Test Configuration

**File:** `playwright.config.js`

**Key settings:**
- Test directory: `./tests`
- Base URL: `http://localhost:4321/workers.github.io`
- Browsers: Chromium, Firefox, WebKit, Mobile Chrome, Mobile Safari
- Auto-starts preview server before tests
- Retries: 2 on CI, 0 locally
- Screenshots: On failure
- Video: Retained on failure
- Trace: On first retry

## Test Commands

See [Build Commands Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Build-Commands#testing) for complete command list.

### Quick Reference

```bash
npm run test              # Run all tests
npm run test:ui           # Interactive UI mode
npm run test:headed       # Visible browser
npm run test:debug        # Debug mode with DevTools
npm run test:links        # Link validation only
npm run test:crawler      # Comprehensive link crawler
npm run test:report       # View HTML report
npm run test:quick        # Quick link check (Node script)
```

## Test Structure

### Basic Test

```javascript
import { test, expect } from '@playwright/test';

test('test name', async ({ page }) => {
  // Test code
});
```

### Test with Fixtures

```javascript
test('test with fixtures', async ({ page, context, browser }) => {
  // page - Browser page
  // context - Browser context
  // browser - Browser instance
});
```

### Test Groups

```javascript
test.describe('Feature Name', () => {
  test.beforeEach(async ({ page }) => {
    // Setup before each test
  });
  
  test('test 1', async ({ page }) => {
    // Test code
  });
  
  test('test 2', async ({ page }) => {
    // Test code
  });
});
```

## Page Navigation

### Basic Navigation

```javascript
await page.goto('http://localhost:4321/');
await page.goto('/about'); // Relative URL
await page.goto('https://example.com'); // Absolute URL
```

### Navigation Options

```javascript
await page.goto(url, {
  waitUntil: 'load', // 'load' | 'domcontentloaded' | 'networkidle' | 'commit'
  timeout: 30000
});
```

### Wait for Navigation

```javascript
// Wait for URL to match pattern
await page.waitForURL('**/success');

// Wait for URL with regex
await page.waitForURL(/\/newsletters\/\d{4}-\d{2}/);

// Wait for navigation after click
await Promise.all([
  page.waitForNavigation(),
  page.click('a')
]);
```

## Element Selection

### By Role (Preferred)

```javascript
page.getByRole('button', { name: 'Submit' })
page.getByRole('heading', { name: 'Title', level: 1 })
page.getByRole('link', { name: 'About' })
page.getByRole('textbox', { name: 'Email' })
page.getByRole('checkbox', { name: 'Subscribe' })
```

### By Label

```javascript
page.getByLabel('Email')
page.getByLabel('Password', { exact: true })
```

### By Text

```javascript
page.getByText('Welcome')
page.getByText(/regex pattern/i)
page.getByText('Hello', { exact: true })
```

### By Test ID

```javascript
page.getByTestId('mobile-menu')
page.getByTestId('submit-button')
```

### By Placeholder

```javascript
page.getByPlaceholder('Enter email')
page.getByPlaceholder(/email/i)
```

### By Alt Text

```javascript
page.getByAltText('Logo')
page.getByAltText(/company logo/i)
```

### By Title

```javascript
page.getByTitle('Tooltip text')
```

### CSS Selectors

```javascript
page.locator('.class-name')
page.locator('#id-name')
page.locator('[data-testid="menu"]')
page.locator('div > p')
page.locator('input[type="email"]')
```

### XPath (Avoid if possible)

```javascript
page.locator('xpath=//button[@id="submit"]')
```

## Actions

### Clicking

```javascript
await page.click('button');
await page.getByRole('button').click();
await page.getByRole('button').click({ button: 'right' }); // Right click
await page.getByRole('button').dblclick(); // Double click
```

### Typing

```javascript
await page.fill('input[name="email"]', 'test@example.com');
await page.getByLabel('Email').fill('test@example.com');
await page.type('input', 'text', { delay: 100 }); // With delay
```

### Keyboard

```javascript
await page.keyboard.press('Enter');
await page.keyboard.press('Tab');
await page.keyboard.press('Escape');
await page.keyboard.type('Hello');
await page.keyboard.press('Control+A'); // Modifiers
await page.keyboard.press('Meta+C'); // Mac command
```

### Selecting

```javascript
await page.selectOption('select[name="country"]', 'US');
await page.getByLabel('Country').selectOption('US');
await page.selectOption('select', { label: 'United States' });
await page.selectOption('select', { value: 'us' });
```

### Checking/Unchecking

```javascript
await page.check('input[type="checkbox"]');
await page.getByLabel('Subscribe').check();
await page.uncheck('input[type="checkbox"]');
```

### Uploading Files

```javascript
await page.setInputFiles('input[type="file"]', 'path/to/file.pdf');
await page.setInputFiles('input[type="file"]', ['file1.pdf', 'file2.pdf']);
```

### Hovering

```javascript
await page.hover('button');
await page.getByRole('button').hover();
```

### Dragging

```javascript
await page.dragAndDrop('#source', '#target');
```

## Assertions

### Visibility

```javascript
await expect(page.getByText('Hello')).toBeVisible();
await expect(page.getByText('Hello')).toBeHidden();
await expect(page.getByText('Hello')).toBeInViewport();
```

### Text Content

```javascript
await expect(page.getByText('Hello')).toHaveText('Hello');
await expect(page.getByText('Hello')).toContainText('Hello');
await expect(page.getByText('Hello')).toHaveText(/Hello/i);
```

### Attributes

```javascript
await expect(page.locator('a')).toHaveAttribute('href', '/about');
await expect(page.locator('img')).toHaveAttribute('alt', 'Logo');
```

### URL

```javascript
await expect(page).toHaveURL('http://localhost:4321/about');
await expect(page).toHaveURL(/\/about/);
```

### Title

```javascript
await expect(page).toHaveTitle('Page Title');
await expect(page).toHaveTitle(/Title/);
```

### Count

```javascript
await expect(page.locator('.item')).toHaveCount(5);
await expect(page.getByRole('link')).toHaveCount(10);
```

### State

```javascript
await expect(page.getByRole('checkbox')).toBeChecked();
await expect(page.getByRole('checkbox')).not.toBeChecked();
await expect(page.getByRole('button')).toBeEnabled();
await expect(page.getByRole('button')).toBeDisabled();
await expect(page.getByRole('textbox')).toBeEditable();
await expect(page.getByRole('textbox')).toBeEmpty();
```

### Focus

```javascript
await expect(page.getByRole('button')).toBeFocused();
```

### Accessibility Snapshots

```javascript
await expect(page.getByRole('navigation')).toMatchAriaSnapshot(`
  - navigation:
    - list:
      - listitem:
        - link "Home":
          - /url: /
`);
```

## Waiting

### Explicit Waits

```javascript
// Wait for element to be visible
await expect(page.getByText('Loaded')).toBeVisible();

// Wait for element to be hidden
await expect(page.getByText('Loading')).toBeHidden();

// Wait for URL
await page.waitForURL('**/success');

// Wait for selector
await page.waitForSelector('.loaded-content');

// Wait for load state
await page.waitForLoadState('load');
await page.waitForLoadState('domcontentloaded');
await page.waitForLoadState('networkidle');
```

### Timeouts

```javascript
// Set test timeout
test.setTimeout(60000); // 60 seconds

// Set action timeout
await page.click('button', { timeout: 10000 });

// Set assertion timeout
await expect(element).toBeVisible({ timeout: 5000 });
```

## Screenshots and Videos

### Screenshots

```javascript
// Full page screenshot
await page.screenshot({ path: 'screenshot.png', fullPage: true });

// Element screenshot
await page.locator('.header').screenshot({ path: 'header.png' });

// Viewport screenshot
await page.screenshot({ path: 'viewport.png' });
```

### Videos

Videos are automatically recorded on failure (configured in `playwright.config.js`).

## Network

### Intercept Requests

```javascript
await page.route('**/api/data', route => {
  route.fulfill({
    status: 200,
    body: JSON.stringify({ data: 'test' })
  });
});
```

### Wait for Response

```javascript
const response = await page.waitForResponse(response => 
  response.url().includes('/api/data') && response.status() === 200
);
const data = await response.json();
```

### Mock API

```javascript
await page.route('**/api/newsletters', async route => {
  const json = [{ id: 1, title: 'Test Newsletter' }];
  await route.fulfill({ json });
});
```

## Mobile Testing

### Mobile Fixtures

```javascript
test('mobile test', async ({ page, isMobile }) => {
  if (isMobile) {
    // Mobile-specific code
  }
});
```

### Skip Based on Device

```javascript
test('desktop only', async ({ page, isMobile }) => {
  test.skip(isMobile, 'Desktop only test');
  // Test code
});

test('mobile only', async ({ page, isMobile }) => {
  test.skip(!isMobile, 'Mobile only test');
  // Test code
});
```

### Viewport Size

```javascript
await page.setViewportSize({ width: 375, height: 667 }); // iPhone
await page.setViewportSize({ width: 1920, height: 1080 }); // Desktop
```

## Test Utilities

### Console Logging

```javascript
// Listen to console
page.on('console', msg => console.log('Console:', msg.text()));

// Console from page
const result = await page.evaluate(() => {
  console.log('From page');
  return 'result';
});
```

### Evaluate JavaScript

```javascript
// Run JavaScript in page context
const result = await page.evaluate(() => {
  return document.title;
});

// Pass arguments
const result = await page.evaluate((arg) => {
  return arg * 2;
}, 5);
```

### Get Element Properties

```javascript
const text = await page.locator('.title').textContent();
const innerHTML = await page.locator('.content').innerHTML();
const value = await page.locator('input').inputValue();
const href = await page.locator('a').getAttribute('href');
const count = await page.locator('.item').count();
```

## Test Organization

### Test Hooks

```javascript
test.beforeAll(async () => {
  // Run once before all tests
});

test.afterAll(async () => {
  // Run once after all tests
});

test.beforeEach(async ({ page }) => {
  // Run before each test
});

test.afterEach(async ({ page }) => {
  // Run after each test
});
```

### Test Groups

```javascript
test.describe('Feature', () => {
  test.describe('Sub-feature', () => {
    test('test', async ({ page }) => {
      // Test code
    });
  });
});
```

### Conditional Tests

```javascript
test('conditional test', async ({ page }) => {
  test.skip(condition, 'Reason to skip');
  test.fixme(condition, 'Test needs fixing');
  test.slow(); // Mark as slow (3x timeout)
});
```

## Parallel Execution

Tests run in parallel by default. Control with:

```javascript
// Run tests serially
test.describe.serial('Serial tests', () => {
  // Tests run one after another
});
```

## Test Reports

### HTML Report

```bash
npm run test:report
```

Shows:
- Test results
- Screenshots
- Videos
- Traces
- Error messages

### JSON Report

Configured in `playwright.config.js` to output `test-results.json`.

## Common Patterns

### Testing Links

```javascript
const links = page.getByRole('link');
const count = await links.count();
for (let i = 0; i < count; i++) {
  const link = links.nth(i);
  const href = await link.getAttribute('href');
  if (href?.startsWith('http')) continue; // Skip external
  await link.click();
  await expect(page).not.toHaveURL(/404/);
  await page.goBack();
}
```

### Testing Forms

```javascript
await page.getByLabel('Name').fill('Test');
await page.getByLabel('Email').fill('test@example.com');
await page.getByRole('button', { name: 'Submit' }).click();
await expect(page.getByText('Success')).toBeVisible();
```

### Testing Navigation

```javascript
await page.goto('http://localhost:4321/');
await page.getByRole('link', { name: 'About' }).click();
await expect(page).toHaveURL(/\/about/);
```

## Related Documentation

- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)
- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Write-Test)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Run-Tests)
- [Playwright API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference-Playwright-API)
- [Playwright Official Docs](https://playwright.dev)
