# Testing Guide

## Table of Contents

- [Testing Strategy](#testing-explanation-strategy)
- [Why Playwright?](#testing-explanation-why-playwright)

---

## Testing Strategy {#testing-explanation-strategy}
## Why We Test

Testing ensures the website works correctly for all users:

- **Prevent Broken Links** - Catch 404s before deployment
- **Ensure Quality** - Verify site works correctly across browsers
- **Regression Prevention** - Changes don't break existing features
- **Accessibility** - Ensure site is usable by everyone
- **Confidence** - Deploy with confidence knowing the site works

## Testing Philosophy

### Test What Users Do

We focus on testing **user-facing functionality**:
- Can users navigate the site?
- Do links work?
- Is content accessible?
- Does the site work on mobile?

### Test the Built Site

We test the **actual production build**, not source code:
- Tests run against the built static site
- Same code that users see
- Catches build-time issues
- Verifies final output

### Test Across Browsers

We test in multiple browsers:
- Chromium (Chrome, Edge)
- Firefox
- WebKit (Safari)
- Mobile browsers

This ensures the site works for all users.

## Testing Approach

### End-to-End Testing

Playwright tests the actual built site:
- **Real browser testing** - Not mocks or stubs
- **Actual user interactions** - Clicks, typing, navigation
- **Full page rendering** - Complete HTML/CSS/JS
- **Network requests** - Real HTTP requests

### What We Test

#### 1. Link Validation

Ensures no broken links:
- **Internal links** - All site pages are accessible
- **External links** - External sites are reachable
- **404 prevention** - No broken pages
- **Navigation structure** - Menus and footers work

#### 2. Navigation

Verifies site structure:
- **Sidebar navigation** - Desktop menu works
- **Mobile menu** - Mobile navigation functions
- **Footer links** - Footer navigation works
- **Breadcrumbs** - If present, they work

#### 3. Content Rendering

Ensures content displays correctly:
- **Page loading** - Pages load without errors
- **Content display** - Text, images, videos render
- **Layout** - Responsive design works
- **Markdown rendering** - Content collections render

#### 4. Accessibility

Basic accessibility checks:
- **ARIA structure** - Proper semantic HTML
- **Keyboard navigation** - Can navigate with keyboard
- **Screen reader compatibility** - ARIA labels present
- **Focus management** - Focus indicators work

#### 5. Responsive Design

Verifies mobile compatibility:
- **Mobile layout** - Works on small screens
- **Desktop layout** - Works on large screens
- **Breakpoints** - Responsive breakpoints function
- **Touch interactions** - Mobile gestures work

## Test Types

### Link Validation Tests

**Purpose:** Ensure all links work

**What they test:**
- Internal links return 200 status
- External links are accessible
- No 404 errors
- Navigation links work

**When they run:**
- On every push
- On pull requests
- Daily (for external links)

### Navigation Structure Tests

**Purpose:** Verify site navigation

**What they test:**
- Sidebar navigation structure
- Mobile menu structure
- Footer navigation
- ARIA snapshots match expected structure

**When they run:**
- On every push
- On pull requests

### Visual Regression Tests

**Purpose:** Catch visual changes (currently skipped)

**What they test:**
- Page appearance
- Layout changes
- Visual bugs

**When they run:**
- Manually (when enabled)

## Test Organization

### Test Files

- `tests/link-validation.spec.js` - Link and navigation tests
- `tests/visuals.spec.ts` - Visual regression (skipped)
- `tests/comprehensive-link-crawler.spec.js` - Full site crawl

### Test Structure

Tests are organized by:
- **Feature** - What's being tested
- **Device** - Desktop vs mobile
- **Type** - Links, navigation, content

## When Tests Run

### Continuous Integration

Tests run automatically:
- **On every push to main** - Catch issues immediately
- **On pull requests** - Verify changes before merge
- **Daily at 6 AM UTC** - Check external links (may change)

### Local Development

Developers run tests:
- **Before committing** - Ensure changes work
- **When debugging** - Verify fixes
- **When adding features** - Test new functionality

## Test Maintenance

### Keeping Tests Updated

- **Update tests when structure changes** - Navigation changes require test updates
- **Add tests for new features** - New pages need tests
- **Remove obsolete tests** - Delete tests for removed features

### Test Reliability

- **Avoid flaky tests** - Use explicit waits, not timeouts
- **Keep tests independent** - Each test should work alone
- **Use stable selectors** - Prefer semantic selectors over CSS

## What We Don't Test

### Unit Tests

- **Not needed** - Static site has minimal logic
- **Astro components** - Simple, don't need unit tests
- **Utility functions** - Minimal, tested through E2E

### Component Tests

- **Not necessary** - Components are simple
- **E2E covers** - End-to-end tests verify components work

### API Tests

- **No backend** - Static site has no API
- **External APIs** - Tested through link validation

### Performance Tests

- **Not in scope** - Could be added later
- **Static site** - Generally fast by nature

## Future Enhancements

Potential additions:
- **Visual regression** - Enable screenshot comparison
- **Performance testing** - Measure load times
- **Accessibility audits** - Automated a11y checks with axe-core
- **Cross-browser testing** - More browser combinations
- **Mobile device testing** - Test on real devices

## Related Documentation

- [Why Playwright?](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Explanation-Why-Playwright)
- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Run-Tests)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)

---

## Why Playwright? {#testing-explanation-why-playwright}
## Why Playwright Was Chosen

Playwright was selected as the testing framework for this project because it provides the best combination of features, reliability, and developer experience for testing a static website.

## Key Advantages

### 1. Real Browser Testing

Playwright runs tests in **actual browsers** (Chromium, Firefox, WebKit), not just headless browsers or mocks. This means:
- Tests reflect real user experience
- Browser-specific bugs are caught
- Cross-browser compatibility is verified
- Mobile browsers are supported

### 2. Fast and Reliable

- **Auto-waiting**: Playwright automatically waits for elements to be ready
- **Parallel execution**: Tests run in parallel by default
- **Retry logic**: Built-in retry on failure (configurable)
- **Fast execution**: Optimized for speed

### 3. Excellent Developer Experience

- **UI Mode**: Interactive test runner with time-travel debugging
- **Debug mode**: Step through tests with DevTools
- **Great error messages**: Clear, actionable error reports
- **Screenshots and videos**: Automatic on failure
- **Trace viewer**: Detailed execution traces

### 4. Powerful Selectors

Playwright provides multiple ways to find elements:
- **Semantic selectors**: `getByRole()`, `getByLabel()`, `getByText()`
- **Test IDs**: `getByTestId()`
- **CSS/XPath**: Traditional selectors when needed

This encourages accessible, maintainable tests.

### 5. Network Control

- **Intercept requests**: Mock API responses
- **Wait for responses**: Test async operations
- **Network conditions**: Simulate slow connections

### 6. Mobile Testing

Built-in support for mobile devices:
- Mobile viewports
- Touch events
- Mobile browser emulation
- Device-specific tests

### 7. Accessibility Testing

- **ARIA snapshots**: Test accessibility structure
- **Screen reader compatibility**: Test with accessibility APIs
- **Keyboard navigation**: Test keyboard interactions

## Comparison to Alternatives

### vs. Jest + Testing Library

**Jest + Testing Library:**
- Unit/component testing focus
- Requires build setup
- Doesn't test actual browser rendering
- Limited network control

**Playwright:**
- End-to-end testing focus
- Tests actual built site
- Full browser capabilities
- Better for integration testing

### vs. Cypress

**Cypress:**
- Good developer experience
- Limited to Chromium-based browsers
- Runs in browser (different architecture)
- Limited parallel execution

**Playwright:**
- All major browsers
- Runs outside browser (more control)
- Better parallel execution
- More powerful network control

### vs. Selenium

**Selenium:**
- Older, more established
- Slower execution
- More complex setup
- Less modern API

**Playwright:**
- Modern, fast
- Simpler setup
- Better API
- More features

## Perfect for This Project

### Static Site Testing

This project is a static site (Astro), which means:
- No server-side rendering during tests
- Fast build and preview
- Perfect for Playwright's approach

### Content-Heavy Site

The site has:
- Many pages and links
- Newsletter content
- Resource pages
- Navigation structure

Playwright excels at:
- Link validation
- Content verification
- Navigation testing
- Accessibility checks

### GitHub Pages Deployment

Since the site deploys to GitHub Pages:
- Static HTML output
- No server needed for testing
- Fast preview server
- Perfect match for Playwright

## Test Strategy

### What We Test

1. **Link Validation**
   - All internal links work
   - External links are accessible
   - No 404 errors

2. **Navigation Structure**
   - Sidebar navigation works
   - Mobile menu functions
   - Footer links work

3. **Content Rendering**
   - Pages load correctly
   - Content displays properly
   - Images load

4. **Accessibility**
   - ARIA structure is correct
   - Keyboard navigation works
   - Screen reader compatibility

5. **Responsive Design**
   - Mobile layout works
   - Desktop layout works
   - Breakpoints function correctly

### What We Don't Test

- **Unit tests**: Not needed for static content
- **Component tests**: Astro components are simple
- **API tests**: No backend API
- **Performance tests**: Not in scope (but could be added)

## Continuous Integration

Playwright integrates well with CI/CD:
- Runs on GitHub Actions
- Parallel execution
- Retry on failure
- HTML reports
- Screenshot artifacts

## Future Possibilities

With Playwright, we could add:
- **Visual regression testing**: Compare screenshots
- **Performance testing**: Measure load times
- **Accessibility audits**: Automated a11y checks
- **Cross-browser testing**: Test in more browsers
- **Mobile device testing**: Test on real devices

## Related Documentation

- [Testing Strategy](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Explanation-Strategy)
- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)
- [Playwright Official Docs](https://playwright.dev/docs/intro)

---