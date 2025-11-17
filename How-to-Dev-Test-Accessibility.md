# How to Test Accessibility

**Type:** How-to Guide  
**Audience:** Developers  
**Goal:** Write accessibility tests for the website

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

- [How to Write a Test](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/How-to-Dev-Write-Test)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Reference-Dev-Testing)
- [WCAG Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [WebAIM Resources](https://webaim.org/resources/)

