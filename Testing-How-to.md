# How-to How-to Guides

## Table of Contents

- [How to Debug Test Failures](#testing--debug-failures)
- [How to Run Tests](#testing--run-tests)
- [How to Test Accessibility](#testing--test-accessibility)
- [How to Write a Test](#testing--write-test)

---

## How to Debug Test Failures {#testing--debug-failures}
## Quick Steps

1. Run tests to see the failure
2. Use UI mode to inspect the failure
3. Identify the root cause
4. Fix the issue
5. Re-run tests to verify

## Understanding Test Failures

### Reading Error Messages

When a test fails, you'll see output like:

```
✗ Newsletter page displays content (2.1s)
  Error: expect(received).toBeVisible()
  
  Expected: visible
  Received: hidden
  
  Call log:
    - expect(page.getByRole('heading', { name: 'Newsletters' })).toBeVisible()
```

**Key information:**
- Test name: What test failed
- Error type: What assertion failed
- Expected vs Received: What was expected vs what happened
- Call log: Which line failed

## Debugging Methods

### Method 1: UI Mode (Recommended)

The easiest way to debug:

```bash
npm run test:ui
```

**Features:**
- See tests running in real-time
- Step through tests line by line
- Inspect page at any point
- See what selectors match
- View screenshots of failures
- Time travel through test execution

**How to use:**
1. Run `npm run test:ui`
2. Click on the failing test
3. Step through the test execution
4. Inspect the page when it fails
5. See what elements are actually on the page

### Method 2: Debug Mode

Run tests with browser DevTools:

```bash
npm run test:debug
```

**Features:**
- Opens browser with DevTools
- Can set breakpoints
- Inspect page state
- Use console to test selectors

### Method 3: Headed Mode

See the browser while tests run:

```bash
npm run test:headed
```

**Use when:**
- You want to see what's happening visually
- UI mode isn't available
- You need to observe animations or transitions

### Method 4: Add Pause

Pause execution at a specific point:

```javascript
test('my test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await page.pause(); // Execution pauses here
  // You can now inspect the page in the browser
});
```

### Method 5: Console Logging

Add logging to understand what's happening:

```javascript
test('debug test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Log page state
  console.log('Page title:', await page.title());
  console.log('Current URL:', page.url());
  
  // Log element state
  const heading = page.getByRole('heading', { name: 'Newsletters' });
  console.log('Heading visible?', await heading.isVisible());
  console.log('Heading text:', await heading.textContent());
  
  // Log all matching elements
  const links = await page.$$eval('a', links => 
    links.map(link => ({ text: link.textContent, href: link.href }))
  );
  console.log('All links:', links);
});
```

## Common Failure Types

### Element Not Found

**Error:** `Timeout waiting for selector` or `Element not found`

**Possible causes:**
- Selector is incorrect
- Element doesn't exist on page
- Element hasn't loaded yet
- Element is in a different state (hidden, removed)

**Solutions:**

1. **Verify selector:**
```javascript
// Use UI mode to see what selectors match
// Or add logging:
const elements = await page.locator('your-selector').count();
console.log('Found elements:', elements);
```

2. **Wait for element:**
```javascript
// ✅ Good - explicit wait
await expect(page.getByRole('heading')).toBeVisible();

// ❌ Bad - no wait
page.getByRole('heading'); // Might not exist yet
```

3. **Check if element exists:**
```javascript
const heading = page.getByRole('heading', { name: 'Newsletters' });
if (await heading.isVisible()) {
  // Element exists and is visible
} else {
  console.log('Element not visible, checking page...');
  await page.screenshot({ path: 'debug.png' });
}
```

### Element Not Visible

**Error:** `Expected: visible, Received: hidden`

**Possible causes:**
- Element is hidden with CSS
- Element is off-screen
- Element is in a collapsed menu
- Element hasn't appeared yet

**Solutions:**

1. **Wait for visibility:**
```javascript
// Wait for element to become visible
await expect(page.getByText('Loading complete')).toBeVisible({ timeout: 10000 });
```

2. **Check if element needs interaction:**
```javascript
// Maybe menu needs to be opened first
await page.getByRole('button', { name: 'Toggle menu' }).click();
await expect(page.getByRole('link', { name: 'About' })).toBeVisible();
```

3. **Check CSS:**
```javascript
// Inspect element styles
const element = page.locator('.hidden-element');
const display = await element.evaluate(el => window.getComputedStyle(el).display);
console.log('Display:', display);
```

### Wrong URL

**Error:** `Expected URL to match /pattern/, but got /different-url/`

**Possible causes:**
- Navigation didn't happen
- Redirect occurred
- Link points to wrong URL

**Solutions:**

1. **Wait for navigation:**
```javascript
// Wait for URL to change
await page.getByRole('link', { name: 'About' }).click();
await page.waitForURL('**/about');
await expect(page).toHaveURL(/\/about/);
```

2. **Check actual URL:**
```javascript
console.log('Current URL:', page.url());
console.log('Expected pattern:', /\/about/);
```

3. **Follow redirects:**
```javascript
// Some links might redirect
const response = await page.goto('http://localhost:4321/old-url');
console.log('Final URL:', response.url());
```

### Assertion Failed

**Error:** `Expected value to equal X, but got Y`

**Possible causes:**
- Content is different than expected
- Data hasn't loaded
- Text includes extra whitespace

**Solutions:**

1. **Check actual value:**
```javascript
const text = await page.getByText('Expected Text').textContent();
console.log('Actual text:', JSON.stringify(text));
console.log('Expected text:', 'Expected Text');
```

2. **Use flexible matching:**
```javascript
// ✅ Good - flexible
await expect(page.getByText(/Newsletters/i)).toBeVisible();

// ❌ Bad - exact match
await expect(page.getByText('Newsletters')).toBeVisible();
```

3. **Normalize whitespace:**
```javascript
const text = await page.locator('.content').textContent();
const normalized = text?.trim().replace(/\s+/g, ' ');
expect(normalized).toBe('Expected text');
```

### Timeout Errors

**Error:** `Test timeout of 30000ms exceeded`

**Possible causes:**
- Page is slow to load
- Network request is hanging
- Infinite loop in test
- Waiting for something that never happens

**Solutions:**

1. **Increase timeout:**
```javascript
test('slow test', async ({ page }) => {
  test.setTimeout(60000); // 60 seconds
  // ...
});
```

2. **Wait for specific condition:**
```javascript
// Wait for network to be idle
await page.waitForLoadState('networkidle');

// Wait for specific element
await page.waitForSelector('.loaded-content', { timeout: 10000 });
```

3. **Check for hanging requests:**
```javascript
// Log network activity
page.on('request', request => console.log('Request:', request.url()));
page.on('response', response => console.log('Response:', response.url(), response.status()));
```

## Step-by-Step Debugging Process

### Step 1: Reproduce the Failure

```bash
npm run test:ui
```

Run the failing test and observe what happens.

### Step 2: Identify the Failure Point

Look at the error message:
- Which line failed?
- What was expected?
- What actually happened?

### Step 3: Inspect the Page State

Use UI mode to:
- See the page at the failure point
- Check what elements are present
- Verify selectors match

### Step 4: Add Diagnostic Code

Add logging to understand state:

```javascript
test('debug failing test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Take screenshot
  await page.screenshot({ path: 'debug-before.png' });
  
  // Log page state
  console.log('URL:', page.url());
  console.log('Title:', await page.title());
  
  // Check for element
  const heading = page.getByRole('heading', { name: 'Newsletters' });
  console.log('Heading count:', await heading.count());
  console.log('Heading visible:', await heading.isVisible());
  
  // Try the assertion
  await expect(heading).toBeVisible();
});
```

### Step 5: Fix the Issue

Based on what you found:
- Fix the selector if wrong
- Add wait if timing issue
- Fix the code if bug
- Update test if expectation wrong

### Step 6: Verify the Fix

```bash
npm run test
```

Re-run tests to ensure they pass.

## Debugging Specific Scenarios

### Flaky Tests

Tests that sometimes pass, sometimes fail:

**Causes:**
- Race conditions
- Timing issues
- External dependencies
- Random data

**Solutions:**

1. **Add explicit waits:**
```javascript
// Wait for specific condition
await expect(page.getByText('Loaded')).toBeVisible();
```

2. **Wait for network:**
```javascript
await page.waitForLoadState('networkidle');
```

3. **Retry logic:**
```javascript
// Playwright config already has retries
// But you can add custom retry:
await expect(async () => {
  const element = page.getByText('Dynamic content');
  await expect(element).toBeVisible();
}).toPass({ timeout: 10000 });
```

### Mobile vs Desktop Differences

**Issue:** Test passes on desktop but fails on mobile

**Solution:**
```javascript
test('responsive test', async ({ page, isMobile }) => {
  await page.goto('http://localhost:4321/');
  
  if (isMobile) {
    // Mobile-specific logic
    await page.getByRole('button', { name: 'Menu' }).click();
    await expect(page.getByTestId('mobile-menu')).toBeVisible();
  } else {
    // Desktop-specific logic
    await expect(page.getByLabel('Sidebar navigation')).toBeVisible();
  }
});
```

### External Link Failures

**Issue:** External links fail intermittently

**Solution:**
```javascript
test('external links', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  const link = page.getByRole('link', { name: 'External Site' });
  const href = await link.getAttribute('href');
  
  // Test link exists, but don't follow it
  expect(href).toBeTruthy();
  
  // Or test with longer timeout
  const response = await page.goto(href, { timeout: 30000, waitUntil: 'domcontentloaded' });
  expect(response.status()).toBeLessThan(400);
});
```

## Using Test Reports

After tests run, view the HTML report:

```bash
npm run test:report
```

**Report includes:**
- Test results
- Screenshots of failures
- Video recordings (if enabled)
- Trace files
- Error messages

## Getting Help

If you're stuck:

1. **Check the error message** - It often tells you what's wrong
2. **Use UI mode** - Visual debugging is powerful
3. **Check Playwright docs** - [playwright.dev](https://playwright.dev)
4. **Ask for help** - Share the error and what you've tried

## Related Documentation

- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Write-Test)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Run-Tests)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)
- [Playwright API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference-Playwright-API)

---

## How to Run Tests {#testing--run-tests}
## Quick Steps

1. Build the site: `npm run build`
2. Run tests: `npm run test`
3. View results
4. Fix any failures

## Prerequisites

Before running tests:

1. **Build the site:**
```bash
npm run build
```

2. **Install Playwright browsers** (first time only):
```bash
npx playwright install
```

## Running Tests

### Run All Tests

```bash
npm run test
```

Runs all tests and shows results in terminal.

### Run Specific Test File

```bash
npm run test tests/link-validation.spec.js
```

### Run Tests in UI Mode

Interactive interface for debugging:

```bash
npm run test:ui
```

Features:
- See tests running in real-time
- Step through tests
- Inspect page at any point
- See what selectors match

### Run Tests with Visible Browser

See the browser while tests run:

```bash
npm run test:headed
```

### Run Tests in Debug Mode

Debug with DevTools:

```bash
npm run test:debug
```

### Run Only Link Tests

```bash
npm run test:links
```

### View Test Reports

After running tests, view HTML report:

```bash
npm run test:report
```

## Understanding Test Output

### Passing Tests

```
✓ Desktop overall Linkage (2.1s)
✓ Mobile overall Linkage (1.8s)

2 passed (5.2s)
```

### Failing Tests

```
✗ Desktop overall Linkage (2.1s)
  Error: expect(received).toBeVisible()
  
  Expected: visible
  Received: hidden
```

## Debugging Test Failures

### 1. Use UI Mode

Best way to debug:

```bash
npm run test:ui
```

- See exactly what's happening
- Inspect elements
- Step through test execution

### 2. Use Debug Mode

```bash
npm run test:debug
```

- Opens browser DevTools
- Can set breakpoints
- Inspect page state

### 3. Add Console Logs

```javascript
test('my test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  console.log('Page title:', await page.title());
  console.log('URL:', page.url());
});
```

### 4. Take Screenshots

```javascript
test('my test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await page.screenshot({ path: 'screenshot.png' });
});
```

### 5. Pause Execution

```javascript
test('my test', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await page.pause();  // Pauses here for inspection
});
```

## Common Test Issues

### Site Not Built

**Error:** `net::ERR_CONNECTION_REFUSED`

**Solution:**
```bash
npm run build
npm run preview  # Or start dev server
```

### Element Not Found

**Error:** `Timeout waiting for selector`

**Solutions:**
- Check selector is correct
- Verify element exists on page
- Add wait: `await expect(...).toBeVisible()`
- Use more specific selector

### Flaky Tests

**Issue:** Tests sometimes pass, sometimes fail

**Solutions:**
- Add explicit waits
- Use `page.waitForLoadState('networkidle')`
- Increase timeout if needed
- Check for race conditions

### Port Already in Use

**Error:** Port 4321 already in use

**Solution:**
- Stop other dev servers
- Or use different port: `npm run preview -- --port 4322`

## Writing Tests

### Basic Test Structure

```javascript
import { test, expect } from '@playwright/test';

test('test name', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await expect(page.getByRole('heading', { name: 'Title' })).toBeVisible();
});
```

### Test Organization

```javascript
test.describe('Newsletter Page', () => {
  test('displays newsletters', async ({ page }) => {
    // Test code
  });
  
  test('links work', async ({ page }) => {
    // Test code
  });
});
```

## Test Best Practices

### 1. Use Semantic Selectors

```javascript
// ✅ Good
page.getByRole('button', { name: 'Submit' })
page.getByLabel('Email')

// ❌ Avoid
page.locator('.btn-submit')
page.locator('#email')
```

### 2. Wait Explicitly

```javascript
// ✅ Good
await expect(page.getByText('Loading complete')).toBeVisible();

// ❌ Avoid
await page.waitForTimeout(1000);  // Unreliable
```

### 3. Keep Tests Independent

Each test should work on its own without depending on others.

### 4. Clean Up

Tests should clean up after themselves (Playwright handles this automatically).

## Continuous Integration

Tests run automatically:
- On every push to main
- On every pull request
- Daily at 6 AM UTC (for external links)

## Related Documentation

- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)
- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Write-Test)
- [How to Debug Test Failures](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Debug-Failures)
- [How to Test Accessibility](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Test-Accessibility)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)
- [Playwright API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference-Playwright-API)
- [Testing Strategy Explanation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Explanation-Strategy)
- [Why Playwright?](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Explanation-Why-Playwright)
- [How to Fix Broken Links](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-How-to-Fix-Broken-Links)

---

## How to Test Accessibility {#testing--test-accessibility}
## Quick Steps

1. Understand accessibility requirements
2. Use Playwright's accessibility features
3. Write accessibility tests
4. Run and verify tests
5. Fix accessibility issues

## Why Test Accessibility

Accessibility ensures:
- **Inclusive design** - Everyone can use the site
- **Legal compliance** - Meets WCAG standards
- **Better UX** - Improves experience for all users
- **SEO benefits** - Search engines favor accessible sites

## Basic Accessibility Testing

### Testing ARIA Labels

```javascript
test('navigation has proper ARIA labels', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check navigation has label
  const nav = page.getByLabel('Sidebar navigation');
  await expect(nav).toBeVisible();
  
  // Check buttons have accessible names
  const menuButton = page.getByRole('button', { name: 'Toggle navigation menu' });
  await expect(menuButton).toBeVisible();
});
```

### Testing Heading Hierarchy

```javascript
test('page has proper heading hierarchy', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check for h1
  const h1 = page.getByRole('heading', { level: 1 });
  await expect(h1).toBeVisible();
  expect(await h1.count()).toBe(1); // Only one h1 per page
  
  // Check headings are in order (no skipping levels)
  const headings = await page.$$eval('h1, h2, h3, h4, h5, h6', headings => 
    headings.map(h => ({ level: parseInt(h.tagName[1]), text: h.textContent }))
  );
  
  let lastLevel = 0;
  for (const heading of headings) {
    expect(heading.level).toBeLessThanOrEqual(lastLevel + 1);
    lastLevel = heading.level;
  }
});
```

### Testing Image Alt Text

```javascript
test('all images have alt text', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  const images = page.locator('img');
  const count = await images.count();
  
  for (let i = 0; i < count; i++) {
    const img = images.nth(i);
    const alt = await img.getAttribute('alt');
    
    // Decorative images can have empty alt, but must have the attribute
    expect(alt).not.toBeNull();
    
    // Informative images should have descriptive alt text
    const role = await img.getAttribute('role');
    if (role !== 'presentation' && role !== 'none') {
      expect(alt?.trim().length).toBeGreaterThan(0);
    }
  }
});
```

### Testing Form Labels

```javascript
test('form inputs have labels', async ({ page }) => {
  await page.goto('http://localhost:4321/contact');
  
  // Check all inputs have associated labels
  const inputs = page.locator('input, textarea, select');
  const count = await inputs.count();
  
  for (let i = 0; i < count; i++) {
    const input = inputs.nth(i);
    const id = await input.getAttribute('id');
    const ariaLabel = await input.getAttribute('aria-label');
    const ariaLabelledBy = await input.getAttribute('aria-labelledby');
    
    // Input must have label via id/label, aria-label, or aria-labelledby
    const hasLabel = id || ariaLabel || ariaLabelledBy;
    expect(hasLabel).toBeTruthy();
  }
});
```

### Testing Keyboard Navigation

```javascript
test('keyboard navigation works', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Tab through interactive elements
  await page.keyboard.press('Tab');
  
  // Check focus is visible
  const focused = page.locator(':focus');
  await expect(focused).toBeVisible();
  
  // Check focus indicator
  const focusStyles = await focused.evaluate(el => {
    const styles = window.getComputedStyle(el);
    return {
      outline: styles.outline,
      outlineWidth: styles.outlineWidth
    };
  });
  
  expect(focusStyles.outlineWidth).not.toBe('0px');
});
```

### Testing Color Contrast

```javascript
test('text has sufficient color contrast', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Get all text elements
  const textElements = page.locator('p, h1, h2, h3, h4, h5, h6, a, span, li');
  const count = await textElements.count();
  
  for (let i = 0; i < Math.min(count, 10); i++) { // Sample first 10
    const element = textElements.nth(i);
    const styles = await element.evaluate(el => {
      const computed = window.getComputedStyle(el);
      return {
        color: computed.color,
        backgroundColor: computed.backgroundColor,
        fontSize: computed.fontSize
      };
    });
    
    // Note: Full contrast checking requires a library
    // This is a basic check - you may want to use axe-core
    expect(styles.color).not.toBe(styles.backgroundColor);
  }
});
```

## Using Accessibility Snapshots

Playwright's `toMatchAriaSnapshot` is great for accessibility testing:

```javascript
test('page structure matches accessibility snapshot', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  await expect(page.getByRole('banner')).toMatchAriaSnapshot(`
    - banner:
      - img "JPMC Workers Alliance Logo"
      - heading "JPMC Workers Alliance" [level=1]
      - navigation:
        - list:
          - listitem:
            - link "Start Here":
              - /url: /
  `);
});
```

## Using axe-core for Comprehensive Testing

For more thorough accessibility testing, use axe-core:

### Installation

```bash
npm install --save-dev @axe-core/playwright
```

### Basic Usage

```javascript
import { injectAxe, checkA11y } from 'axe-playwright';

test('page has no accessibility violations', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Inject axe-core
  await injectAxe(page);
  
  // Check for violations
  await checkA11y(page);
});
```

### With Specific Rules

```javascript
test('page meets WCAG AA standards', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await injectAxe(page);
  
  await checkA11y(page, {
    rules: {
      'color-contrast': { enabled: true },
      'keyboard-navigation': { enabled: true },
      'aria-required-attributes': { enabled: true },
    }
  });
});
```

### Getting Violation Details

```javascript
test('accessibility violations are reported', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  await injectAxe(page);
  
  try {
    await checkA11y(page);
  } catch (error) {
    // Error contains detailed violation information
    console.log('Accessibility violations:', error);
    throw error;
  }
});
```

## Testing Screen Reader Compatibility

### Testing ARIA Roles

```javascript
test('elements have correct ARIA roles', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check main landmarks
  await expect(page.getByRole('banner')).toBeVisible();
  await expect(page.getByRole('main')).toBeVisible();
  await expect(page.getByRole('contentinfo')).toBeVisible();
  
  // Check navigation
  const nav = page.getByRole('navigation');
  await expect(nav).toBeVisible();
  
  // Check buttons
  const buttons = page.getByRole('button');
  const buttonCount = await buttons.count();
  expect(buttonCount).toBeGreaterThan(0);
});
```

### Testing ARIA Attributes

```javascript
test('interactive elements have proper ARIA attributes', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check buttons have accessible names
  const buttons = page.locator('button');
  const count = await buttons.count();
  
  for (let i = 0; i < count; i++) {
    const button = buttons.nth(i);
    const ariaLabel = await button.getAttribute('aria-label');
    const textContent = await button.textContent();
    const ariaLabelledBy = await button.getAttribute('aria-labelledby');
    
    // Button must have accessible name
    const hasName = ariaLabel || textContent?.trim() || ariaLabelledBy;
    expect(hasName).toBeTruthy();
  }
});
```

## Testing Focus Management

```javascript
test('focus management works correctly', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Open mobile menu
  const menuButton = page.getByRole('button', { name: 'Toggle navigation menu' });
  await menuButton.click();
  
  // Check focus is managed
  const menu = page.getByTestId('mobile-menu');
  await expect(menu).toBeVisible();
  
  // First link should be focusable
  const firstLink = menu.getByRole('link').first();
  await expect(firstLink).toBeVisible();
  
  // Tab should move focus
  await page.keyboard.press('Tab');
  const focused = page.locator(':focus');
  await expect(focused).toBeVisible();
});
```

## Testing Skip Links

```javascript
test('skip links work', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check for skip link
  const skipLink = page.getByRole('link', { name: /skip to main content/i });
  
  if (await skipLink.count() > 0) {
    // Skip link should be first focusable element
    await page.keyboard.press('Tab');
    const focused = page.locator(':focus');
    const focusedText = await focused.textContent();
    expect(focusedText?.toLowerCase()).toContain('skip');
    
    // Clicking skip link should move focus to main
    await skipLink.click();
    const main = page.getByRole('main');
    const mainFocused = await main.evaluate(el => el === document.activeElement);
    expect(mainFocused).toBeTruthy();
  }
});
```

## Common Accessibility Issues to Test

### 1. Missing Alt Text

```javascript
test('images have alt text', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  const images = page.locator('img:not([alt])');
  const count = await images.count();
  expect(count).toBe(0);
});
```

### 2. Missing Form Labels

```javascript
test('form inputs have labels', async ({ page }) => {
  await page.goto('http://localhost:4321/contact');
  const inputs = page.locator('input:not([aria-label]):not([aria-labelledby])');
  const count = await inputs.count();
  expect(count).toBe(0);
});
```

### 3. Missing Heading Hierarchy

```javascript
test('headings are in order', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  // Implementation from earlier example
});
```

### 4. Keyboard Traps

```javascript
test('no keyboard traps', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Tab through all focusable elements
  const focusable = page.locator('a, button, input, textarea, select, [tabindex]:not([tabindex="-1"])');
  const count = await focusable.count();
  
  // Should be able to tab through all
  for (let i = 0; i < count; i++) {
    await page.keyboard.press('Tab');
    const focused = page.locator(':focus');
    await expect(focused).toBeVisible();
  }
});
```

### 5. Color-Only Information

```javascript
test('information not conveyed by color alone', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Check error messages have text, not just color
  const errorMessages = page.locator('[class*="error"], [class*="danger"]');
  const count = await errorMessages.count();
  
  for (let i = 0; i < count; i++) {
    const error = errorMessages.nth(i);
    const text = await error.textContent();
    const ariaLabel = await error.getAttribute('aria-label');
    const role = await error.getAttribute('role');
    
    // Error should have text or ARIA label
    expect(text?.trim() || ariaLabel || role).toBeTruthy();
  }
});
```

## Running Accessibility Tests

```bash
# Run all tests (includes accessibility)
npm run test

# Run specific accessibility test
npm run test tests/accessibility.spec.js

# Run in UI mode to see violations
npm run test:ui
```

## Best Practices

### 1. Test Early and Often

Run accessibility tests as part of your regular test suite.

### 2. Test Real User Scenarios

Test how users actually interact with the site:

```javascript
test('user can navigate with keyboard', async ({ page }) => {
  await page.goto('http://localhost:4321/');
  
  // Tab to navigation
  await page.keyboard.press('Tab');
  await page.keyboard.press('Tab');
  
  // Press Enter to activate link
  await page.keyboard.press('Enter');
  
  // Should navigate
  await expect(page).not.toHaveURL(/\/$/);
});
```

### 3. Test with Screen Readers

While automated tests are good, also test with actual screen readers:
- NVDA (Windows, free)
- JAWS (Windows, paid)
- VoiceOver (Mac, built-in)
- TalkBack (Android, built-in)

### 4. Use Semantic HTML

Prefer semantic HTML over ARIA when possible:

```html
<!-- ✅ Good -->
<nav>
  <ul>
    <li><a href="/">Home</a></li>
  </ul>
</nav>

<!-- ❌ Avoid -->
<div role="navigation">
  <div role="list">
    <div role="listitem"><a href="/">Home</a></div>
  </div>
</div>
```

## Related Documentation

- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Write-Test)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)
- [WCAG Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [WebAIM Resources](https://webaim.org/resources/)

---

## How to Write a Test {#testing--write-test}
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

- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Run-Tests)
- [How to Debug Test Failures](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Debug-Failures)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)
- [Playwright API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference-Playwright-API)

---