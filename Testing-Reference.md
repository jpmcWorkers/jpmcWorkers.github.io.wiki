# Testing Reference

**Type:** Reference  
**Audience:** Developers

## Test Framework

**Official Documentation:** [playwright.dev](https://playwright.dev/docs)

**[Playwright](https://playwright.dev)** - End-to-end testing framework that runs tests in real browsers.

## Test Files

- `tests/link-validation.spec.js` - Link validation and navigation structure tests
- `tests/visuals.spec.ts` - Visual regression tests (currently skipped)
- `tests/comprehensive-link-crawler.spec.js` - Comprehensive link crawling tests

## Test Configuration

**File:** `playwright.config.js`

**Playwright Documentation:** [Configuration](https://playwright.dev/docs/test-configuration)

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

See [Build Commands Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--build-commands) for complete command list.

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

**Playwright Documentation:** [Writing Tests](https://playwright.dev/docs/writing-tests) | [Test Structure](https://playwright.dev/docs/writing-tests#test-structure)

### Basic Test

```javascript
import { test, expect } from '@[playwright](https://playwright.dev)/test';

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

**Playwright API:** [Page Navigation](https://playwright.dev/docs/navigations)

### Basic Navigation

**See:** [page.goto() API](https://playwright.dev/docs/api/class-page#page-goto)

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

**Playwright Documentation:** [Locators Guide](https://playwright.dev/docs/locators) | [Best Practices](https://playwright.dev/docs/locators#locator-best-practices)

### By Role (Preferred)

**See:** [getByRole() API](https://playwright.dev/docs/api/class-page#page-get-by-role)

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

**See:** [CSS Selectors](https://playwright.dev/docs/selectors#css-selector) | [locator() API](https://playwright.dev/docs/api/class-page#page-locator)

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

**Playwright API:** [Test Assertions](https://playwright.dev/docs/test-assertions) | [expect API](https://playwright.dev/docs/api/class-playwrightassertions) | [All Assertion Methods](https://playwright.dev/docs/test-assertions#list-of-assertions)

### Visibility

**See:** [Visibility Assertions](https://playwright.dev/docs/test-assertions#expectlocatortobevisibleoptions)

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

Videos are automatically recorded on failure (configured in `[playwright](https://playwright.dev).config.js`).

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

Configured in `[playwright](https://playwright.dev).config.js` to output `test-results.json`.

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
- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to#testing--write-test)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to#testing--run-tests)
- [[Playwright](https://playwright.dev) API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference#[playwright](https://playwright.dev)-api)
- [[Playwright](https://playwright.dev) Official Docs](https://[playwright](https://playwright.dev).dev)

---

## [Playwright](https://playwright.dev) API Reference {#[playwright](https://playwright.dev)-api}
[Playwright](https://playwright.dev) API Reference
Complete reference for [Playwright](https://playwright.dev) APIs used in this project.

## Test Function

### `test(name, fn)`

Defines a test case.

```javascript
test('test name', async ({ page }) => {
  // Test code
});
```

**Parameters:**
- `name` (string) - Test name
- `fn` (function) - Test function receiving fixtures

**Fixtures available:**
- `page` - Browser page
- `context` - Browser context
- `browser` - Browser instance
- `isMobile` - Boolean indicating mobile device

### `test.describe(name, fn)`

Groups related tests.

```javascript
test.describe('Feature', () => {
  test('test 1', async ({ page }) => {});
  test('test 2', async ({ page }) => {});
});
```

### `test.beforeEach(fn)`

Runs before each test in the group.

```javascript
test.beforeEach(async ({ page }) => {
  await page.goto('http://localhost:4321/');
});
```

### `test.afterEach(fn)`

Runs after each test in the group.

### `test.beforeAll(fn)`

Runs once before all tests in the group.

### `test.afterAll(fn)`

Runs once after all tests in the group.

### `test.skip(condition, reason)`

Skips test if condition is true.

```javascript
test('mobile test', async ({ page, isMobile }) => {
  test.skip(!isMobile, 'Mobile only');
});
```

### `test.setTimeout(timeout)`

Sets test timeout in milliseconds.

```javascript
test('slow test', async ({ page }) => {
  test.setTimeout(60000); // 60 seconds
});
```

## Page API

### Navigation

#### `page.goto(url, options?)`

Navigates to a URL.

```javascript
await page.goto('http://localhost:4321/');
await page.goto('/about');
await page.goto('https://example.com', {
  waitUntil: 'networkidle',
  timeout: 30000
});
```

**Options:**
- `waitUntil`: 'load' | 'domcontentloaded' | 'networkidle' | 'commit'
- `timeout`: Timeout in milliseconds

#### `page.goBack(options?)`

Goes back in history.

```javascript
await page.goBack();
await page.goBack({ waitUntil: 'networkidle' });
```

#### `page.goForward(options?)`

Goes forward in history.

#### `page.reload(options?)`

Reloads the page.

```javascript
await page.reload();
await page.reload({ waitUntil: 'networkidle' });
```

#### `page.waitForURL(url, options?)`

Waits for URL to match.

```javascript
await page.waitForURL('**/success');
await page.waitForURL(/\/newsletters\/\d{4}-\d{2}/);
```

### Locators

**Playwright API:** [Locators](https://playwright.dev/docs/locators)

#### `page.locator(selector)`

Creates a locator for an element.

```javascript
const button = page.locator('button');
const item = page.locator('.item');
```

#### `page.getByRole(role, options?)`

Locates by ARIA role.

```javascript
page.getByRole('button', { name: 'Submit' });
page.getByRole('heading', { name: 'Title', level: 1 });
page.getByRole('link', { name: 'About' });
```

**Common roles:** button, link, heading, textbox, checkbox, radio, combobox, listbox, option, img, navigation, main, banner, contentinfo, article, region

#### `page.getByLabel(text, options?)`

Locates by label.

```javascript
page.getByLabel('Email');
page.getByLabel('Password', { exact: true });
```

#### `page.getByText(text, options?)`

Locates by text content.

```javascript
page.getByText('Welcome');
page.getByText(/regex/i);
page.getByText('Hello', { exact: true });
```

#### `page.getByTestId(testId)`

Locates by test ID.

```javascript
page.getByTestId('mobile-menu');
```

#### `page.getByPlaceholder(text, options?)`

Locates by placeholder.

```javascript
page.getByPlaceholder('Enter email');
```

#### `page.getByAltText(text, options?)`

Locates by alt text.

```javascript
page.getByAltText('Logo');
```

#### `page.getByTitle(text, options?)`

Locates by title attribute.

```javascript
page.getByTitle('Tooltip');
```

### Actions

#### `page.click(selector, options?)`

Clicks an element.

```javascript
await page.click('button');
await page.click('button', { button: 'right' }); // Right click
await page.click('button', { clickCount: 2 }); // Double click
```

#### `page.fill(selector, value)`

Fills an input field.

```javascript
await page.fill('input[name="email"]', 'test@example.com');
```

#### `page.type(selector, text, options?)`

Types text with optional delay.

```javascript
await page.type('input', 'Hello', { delay: 100 });
```

#### `page.press(selector, key)`

Presses a key.

```javascript
await page.press('input', 'Enter');
```

#### `page.selectOption(selector, value)`

Selects an option.

```javascript
await page.selectOption('select', 'value');
await page.selectOption('select', { label: 'Option' });
await page.selectOption('select', { index: 0 });
```

#### `page.check(selector)`

Checks a checkbox.

```javascript
await page.check('input[type="checkbox"]');
```

#### `page.uncheck(selector)`

Unchecks a checkbox.

#### `page.hover(selector)`

Hovers over an element.

```javascript
await page.hover('button');
```

#### `page.dragAndDrop(source, target)`

Drags and drops.

```javascript
await page.dragAndDrop('#source', '#target');
```

#### `page.setInputFiles(selector, files)`

Uploads files.

```javascript
await page.setInputFiles('input[type="file"]', 'file.pdf');
await page.setInputFiles('input[type="file"]', ['file1.pdf', 'file2.pdf']);
```

### Waiting

#### `page.waitForSelector(selector, options?)`

Waits for selector to appear.

```javascript
await page.waitForSelector('.loaded');
await page.waitForSelector('.loaded', { state: 'visible' });
```

**States:** 'attached' | 'detached' | 'visible' | 'hidden'

#### `page.waitForLoadState(state, options?)`

Waits for load state.

```javascript
await page.waitForLoadState('load');
await page.waitForLoadState('domcontentloaded');
await page.waitForLoadState('networkidle');
```

#### `page.waitForTimeout(timeout)`

Waits for timeout (avoid if possible).

```javascript
await page.waitForTimeout(1000); // 1 second
```

### Properties

#### `page.url()`

Gets current URL.

```javascript
const url = page.url();
```

#### `page.title()`

Gets page title.

```javascript
const title = await page.title();
```

#### `page.viewportSize()`

Gets viewport size.

```javascript
const size = page.viewportSize();
// { width: 1280, height: 720 }
```

#### `page.setViewportSize(size)`

Sets viewport size.

```javascript
await page.setViewportSize({ width: 375, height: 667 });
```

### Screenshots

#### `page.screenshot(options?)`

Takes a screenshot.

```javascript
await page.screenshot({ path: 'screenshot.png' });
await page.screenshot({ path: 'screenshot.png', fullPage: true });
```

**Options:**
- `path`: File path
- `fullPage`: Capture full scrollable page
- `clip`: Capture specific area `{ x, y, width, height }`

### Network

#### `page.route(url, handler)`

Intercepts network requests.

```javascript
await page.route('**/api/data', route => {
  route.fulfill({
    status: 200,
    body: JSON.stringify({ data: 'test' })
  });
});
```

#### `page.waitForResponse(predicate, options?)`

Waits for response.

```javascript
const response = await page.waitForResponse(response => 
  response.url().includes('/api/data')
);
```

#### `page.waitForRequest(predicate, options?)`

Waits for request.

### Events

#### `page.on(event, handler)`

Listens to page events.

```javascript
page.on('console', msg => console.log(msg.text()));
page.on('dialog', dialog => dialog.accept());
page.on('request', request => console.log(request.url()));
page.on('response', response => console.log(response.status()));
```

## Locator API

### Actions

#### `locator.click(options?)`

Clicks the element.

```javascript
await page.getByRole('button').click();
```

#### `locator.fill(value)`

Fills the input.

```javascript
await page.getByLabel('Email').fill('test@example.com');
```

#### `locator.hover()`

Hovers over the element.

#### `locator.dblclick()`

Double clicks the element.

### Properties

#### `locator.textContent()`

Gets text content.

```javascript
const text = await page.locator('.title').textContent();
```

#### `locator.innerText()`

Gets inner text.

#### `locator.innerHTML()`

Gets inner HTML.

#### `locator.count()`

Gets count of matching elements.

```javascript
const count = await page.locator('.item').count();
```

#### `locator.isVisible()`

Checks if visible.

```javascript
const visible = await page.locator('.item').isVisible();
```

#### `locator.isHidden()`

Checks if hidden.

#### `locator.isEnabled()`

Checks if enabled.

#### `locator.isChecked()`

Checks if checked.

#### `locator.getAttribute(name)`

Gets attribute value.

```javascript
const href = await page.locator('a').getAttribute('href');
```

#### `locator.inputValue()`

Gets input value.

```javascript
const value = await page.locator('input').inputValue();
```

### Chaining

#### `locator.nth(index)`

Gets nth element.

```javascript
const first = page.locator('.item').nth(0);
const last = page.locator('.item').nth(-1);
```

#### `locator.first()`

Gets first element.

```javascript
const first = page.locator('.item').first();
```

#### `locator.last()`

Gets last element.

#### `locator.locator(selector)`

Finds descendant.

```javascript
const link = page.locator('.card').locator('a');
```

## Expect API

### Visibility

#### `expect(locator).toBeVisible(options?)`

Asserts element is visible.

```javascript
await expect(page.getByText('Hello')).toBeVisible();
await expect(page.getByText('Hello')).toBeVisible({ timeout: 5000 });
```

#### `expect(locator).toBeHidden()`

Asserts element is hidden.

#### `expect(locator).toBeInViewport()`

Asserts element is in viewport.

### Text

#### `expect(locator).toHaveText(text, options?)`

Asserts text content.

```javascript
await expect(page.getByText('Hello')).toHaveText('Hello');
await expect(page.getByText('Hello')).toHaveText(/Hello/i);
```

#### `expect(locator).toContainText(text, options?)`

Asserts contains text.

```javascript
await expect(page.getByText('Hello')).toContainText('ell');
```

### Attributes

#### `expect(locator).toHaveAttribute(name, value, options?)`

Asserts attribute value.

```javascript
await expect(page.locator('a')).toHaveAttribute('href', '/about');
```

### URL and Title

#### `expect(page).toHaveURL(url, options?)`

Asserts page URL.

```javascript
await expect(page).toHaveURL('http://localhost:4321/about');
await expect(page).toHaveURL(/\/about/);
```

#### `expect(page).toHaveTitle(title, options?)`

Asserts page title.

```javascript
await expect(page).toHaveTitle('Page Title');
await expect(page).toHaveTitle(/Title/);
```

### Count

#### `expect(locator).toHaveCount(count)`

Asserts element count.

```javascript
await expect(page.locator('.item')).toHaveCount(5);
```

### State

#### `expect(locator).toBeChecked()`

Asserts checkbox/radio is checked.

#### `expect(locator).toBeEnabled()`

Asserts element is enabled.

#### `expect(locator).toBeDisabled()`

Asserts element is disabled.

#### `expect(locator).toBeEditable()`

Asserts element is editable.

#### `expect(locator).toBeEmpty()`

Asserts element is empty.

#### `expect(locator).toBeFocused()`

Asserts element is focused.

### Accessibility

#### `expect(locator).toMatchAriaSnapshot(snapshot)`

Asserts ARIA snapshot.

```javascript
await expect(page.getByRole('navigation')).toMatchAriaSnapshot(`
  - navigation:
    - list:
      - listitem:
        - link "Home":
          - /url: /
`);
```

## Keyboard API

### `page.keyboard.press(key)`

Presses a key.

```javascript
await page.keyboard.press('Enter');
await page.keyboard.press('Tab');
await page.keyboard.press('Escape');
await page.keyboard.press('Control+A');
await page.keyboard.press('Meta+C'); // Mac command
```

### `page.keyboard.type(text, options?)`

Types text.

```javascript
await page.keyboard.type('Hello');
await page.keyboard.type('Hello', { delay: 100 });
```

### `page.keyboard.down(key)`

Holds key down.

```javascript
await page.keyboard.down('Shift');
await page.keyboard.press('a');
await page.keyboard.up('Shift');
```

### `page.keyboard.up(key)`

Releases key.

## Related Documentation

- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)
- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to#testing--write-test)
- [[Playwright](https://playwright.dev) Official API Docs](https://[playwright](https://playwright.dev).dev/docs/api/class-[playwright](https://playwright.dev))
