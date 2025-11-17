# How to Debug Test Failures

**Type:** How-to Guide  
**Audience:** Developers  
**Goal:** Debug and fix failing Playwright tests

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

