# Playwright API Reference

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