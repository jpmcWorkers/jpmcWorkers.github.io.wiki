# How-to How-to Guides

## Table of Contents

- [How to Add an API Endpoint](#development--add-api-endpoint)
- [How to Add a Content Collection](#development--add-content-collection)
- [How to Add a New Page](#development--add-new-page)
- [How to Create a Component](#development--create-component)
- [How to Deploy Changes](#development--deploy-changes)
- [How to Fix Broken Links](#development--fix-broken-links)
- [How to Modify Navigation](#development--modify-navigation)

---

## How to Add an API Endpoint {#development--add-api-endpoint}
## Important Note

This project uses **static site generation** (`output: 'static'` in `astro.config.mjs`). API endpoints require server-side rendering.

**Current setup:** Static only - API endpoints won't work.

**To use API endpoints:** Change to server mode (not recommended for GitHub Pages).

## Static Site Limitations

GitHub Pages only serves static files. API endpoints require:
- Server-side code execution
- Dynamic request handling
- Not supported on GitHub Pages

## Alternatives for Static Sites

### 1. External API

Use an external API service:
- Vercel Functions
- Netlify Functions
- Cloudflare Workers
- AWS Lambda

### 2. Client-Side Only

Handle everything in the browser:

```astro
---
// No server-side code needed
---

<script>
  // Client-side API call
  fetch('https://external-api.com/data')
    .then(res => res.json())
    .then(data => {
      // Handle data
    });
</script>
```

### 3. Build-Time Data

Fetch data at build time:

```astro
---
// Fetches at build time, not runtime
const response = await fetch('https://api.example.com/data');
const data = await response.json();
---

<div>
  {data.map(item => <div>{item.name}</div>)}
</div>
```

## If You Need API Endpoints

If you absolutely need API endpoints, you'll need to:

1. **Change to server mode** in `astro.config.mjs`:
```javascript
export default defineConfig({
  output: 'server',  // Changed from 'static'
  // ...
});
```

2. **Deploy to a platform that supports SSR:**
   - Vercel
   - Netlify
   - Cloudflare Pages
   - Not GitHub Pages

3. **Create API route** in `src/pages/api/`:

```typescript
// src/pages/api/data.ts
export async function GET() {
  return new Response(JSON.stringify({ data: 'value' }), {
    headers: { 'Content-Type': 'application/json' }
  });
}
```

## Current API-Like Endpoints

The project has some endpoints in `src/pages/api/` that work differently:

### Download Endpoints

These generate files at build time, not runtime.

### Image Endpoints

Similar - static generation, not dynamic API.

## Recommendation

For this project (GitHub Pages):
- Use build-time data fetching
- Use external APIs from client-side
- Avoid server-side API endpoints

## Related Documentation

- [Architecture Overview](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Explanation-Architecture-Overview)
- [Deployment Workflow](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Explanation-Deployment-Workflow)
- [Project Structure Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Project-Structure)

---

## How to Add a Content Collection {#development--add-content-collection}
## Quick Steps

1. Define collection schema in `src/content/config.ts`
2. Create loader for content files
3. Export collection
4. Use collection in pages
5. Test

## Detailed Instructions

### Step 1: Define the Schema

Open `src/content/config.ts` and add your collection:

```typescript
import { defineCollection, z } from 'astro:content';

const myCollection = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/pages/my-content' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    author: z.string().optional(),
    tags: z.array(z.string()).default([]),
  }),
});
```

### Step 2: Export the Collection

Add to the `collections` export:

```typescript
export const collections = {
  'resources': resourcesCollection,
  'newsletters': newslettersCollection,
  'myCollection': myCollection,  // Add here
};
```

### Step 3: Create Content Files

Create content files matching your loader pattern:

```
src/pages/my-content/
  ├── item-1.md
  ├── item-2.md
  └── ...
```

### Step 4: Add Frontmatter

Each content file needs frontmatter matching your schema:

```markdown
---
title: "My Item"
date: 2025-01-01
author: "Author Name"
tags: ["tag1", "tag2"]
---

Content here...
```

### Step 5: Use the Collection

Query the collection in pages:

```astro
---
import { getCollection } from 'astro:content';

const items = await getCollection('myCollection');
---

<div>
  {items.map(item => (
    <div>
      <h2>{item.data.title}</h2>
      <p>{item.data.date.toLocaleDateString()}</p>
    </div>
  ))}
</div>
```

## Complete Example

### 1. Define Collection

```typescript
// src/content/config.ts
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blogCollection = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/pages/blog' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    author: z.string(),
    excerpt: z.string().optional(),
    featured: z.boolean().default(false),
    tags: z.array(z.string()).default([]),
  }),
});

export const collections = {
  'resources': resourcesCollection,
  'newsletters': newslettersCollection,
  'blog': blogCollection,  // Add here
};
```

### 2. Create Content Files

Create `src/pages/blog/first-post.md`:

```markdown
---
title: "First Blog Post"
date: 2025-01-15
author: "John Doe"
excerpt: "This is my first blog post"
featured: true
tags: ["announcement", "update"]
---

# First Blog Post

Content here...
```

### 3. Create Listing Page

Create `src/pages/blog/index.astro`:

```astro
---
import Layout from '../../layouts/Layout.astro';
import { getCollection } from 'astro:content';

const posts = await getCollection('blog');
const sortedPosts = posts.sort((a, b) => 
  b.data.date.getTime() - a.data.date.getTime()
);
---

<Layout title="Blog">
  <div class="max-w-4xl mx-auto">
    <h1 class="text-3xl font-bold mb-8">Blog</h1>
    
    <div class="grid gap-6">
      {sortedPosts.map(post => (
        <article class="bg-white p-6 rounded-lg shadow-md">
          <h2 class="text-2xl font-semibold mb-2">
            <a href={`/blog/${post.id}`}>{post.data.title}</a>
          </h2>
          <p class="text-gray-600 mb-4">
            {post.data.excerpt || post.data.title}
          </p>
          <div class="text-sm text-gray-500">
            By {post.data.author} on {post.data.date.toLocaleDateString()}
          </div>
        </article>
      ))}
    </div>
  </div>
</Layout>
```

### 4. Create Detail Page

Create `src/pages/blog/[slug].astro`:

```astro
---
import Layout from '../../layouts/Layout.astro';
import { getEntry } from 'astro:content';

const { slug } = Astro.params;
const post = await getEntry('blog', slug);

if (!post) {
  return Astro.redirect('/404');
}
---

<Layout title={post.data.title}>
  <article class="max-w-4xl mx-auto prose">
    <header class="mb-8">
      <h1 class="text-4xl font-bold mb-4">{post.data.title}</h1>
      <div class="text-gray-600">
        By {post.data.author} on {post.data.date.toLocaleDateString()}
      </div>
    </header>
    <Content />
  </article>
</Layout>
```

## Schema Options

### Required Fields

```typescript
schema: z.object({
  title: z.string(),  // Required
  date: z.coerce.date(),  // Required
})
```

### Optional Fields

```typescript
schema: z.object({
  title: z.string(),
  description: z.string().optional(),  // Optional
  tags: z.array(z.string()).default([]),  // Optional with default
})
```

### Field Types

```typescript
schema: z.object({
  title: z.string(),
  count: z.number(),
  isActive: z.boolean(),
  date: z.coerce.date(),
  tags: z.array(z.string()),
  metadata: z.object({
    key: z.string(),
    value: z.string(),
  }),
})
```

## File-Based Collections

For non-Markdown content (like images):

```typescript
const imageCollection = defineCollection({
  loader: loadContentInDirectory(imagePath),
  schema: z.object({
    name: z.string(),
    file: z.string(),
    type: z.enum(['png', 'jpg', 'jpeg']),
    width: z.number().optional(),
    height: z.number().optional(),
  }),
});
```

See `src/content/config.ts` for the `loadContentInDirectory` implementation.

## Filtering Collections

Filter when querying:

```astro
---
const featuredPosts = await getCollection('blog', ({ data }) => {
  return data.featured === true;
});
---
```

## Troubleshooting

### Collection not found

- Verify collection is exported in `collections`
- Check collection name matches exactly
- Restart dev server

### Schema validation errors

- Check frontmatter matches schema
- Verify required fields are present
- Check field types match (string, number, date, etc.)

### Files not loading

- Verify loader pattern matches file locations
- Check file paths are correct
- Ensure files have correct extension

## Related Documentation

- [Content Collections Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-04-Content-Collections)
- [Content Schemas Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Content-Schemas)
- [Content Collections Explained](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Explanation-Content-Collections)

---

## How to Add a New Page {#development--add-new-page}
## Quick Steps

1. Create a new file in `src/pages/`
2. Add frontmatter and content
3. Use the Layout component
4. Test the page
5. Commit and push

## Detailed Instructions

### Step 1: Choose the File Location

Pages use file-based routing:
- `src/pages/about.astro` → `/about`
- `src/pages/contact.astro` → `/contact`
- `src/pages/team/index.astro` → `/team`
- `src/pages/blog/[slug].astro` → `/blog/any-slug` (dynamic)

### Step 2: Create the Page File

Create a new `.astro` file in `src/pages/`:

```astro
---
import Layout from '../layouts/Layout.astro';
---

<Layout title="Page Title">
  <div class="max-w-4xl mx-auto">
    <h1 class="text-3xl font-bold text-jpmc-dark mb-4">Page Title</h1>
    <p>Page content goes here.</p>
  </div>
</Layout>
```

### Step 3: Add Content

Add your content inside the Layout component:

```astro
---
import Layout from '../layouts/Layout.astro';
---

<Layout title="About Us">
  <div class="max-w-4xl mx-auto">
    <h1 class="text-3xl font-bold text-jpmc-dark mb-4">About Us</h1>
    
    <section class="mb-8">
      <h2 class="text-2xl font-semibold text-jpmc-blue mb-4">Our Mission</h2>
      <p class="text-gray-700 mb-4">
        Content here...
      </p>
    </section>
  </div>
</Layout>
```

### Step 4: Use Components

Import and use existing components:

```astro
---
import Layout from '../layouts/Layout.astro';
import Button from '../components/Button.astro';
import Card from '../components/Card.astro';
---

<Layout title="Page Title">
  <div class="max-w-4xl mx-auto">
    <Card 
      title="Card Title"
      description="Card description"
    />
    
    <Button href="/join-us">Join Us</Button>
  </div>
</Layout>
```

### Step 5: Test the Page

1. Start dev server: `npm run dev`
2. Visit `http://localhost:4321/your-page`
3. Verify it looks correct
4. Check responsive design (resize browser)

### Step 6: Commit and Push

```bash
git add src/pages/your-page.astro
git commit -m "Add new page: Your Page"
git push
```

## Examples

### Simple Static Page

```astro
---
import Layout from '../layouts/Layout.astro';
---

<Layout title="Contact">
  <div class="max-w-4xl mx-auto">
    <h1 class="text-3xl font-bold text-jpmc-dark mb-4">Contact Us</h1>
    <p class="text-gray-700">Email: jpmcWorkers@gmail.com</p>
  </div>
</Layout>
```

### Page with Data

```astro
---
import Layout from '../layouts/Layout.astro';

const teamMembers = [
  { name: "John", role: "Organizer" },
  { name: "Jane", role: "Coordinator" },
];
---

<Layout title="Team">
  <div class="max-w-4xl mx-auto">
    <h1 class="text-3xl font-bold text-jpmc-dark mb-4">Our Team</h1>
    
    <div class="grid md:grid-cols-2 gap-6">
      {teamMembers.map(member => (
        <div class="bg-white p-6 rounded-lg shadow-md">
          <h3 class="text-xl font-semibold">{member.name}</h3>
          <p class="text-gray-600">{member.role}</p>
        </div>
      ))}
    </div>
  </div>
</Layout>
```

## Markdown Pages

For content-heavy pages, use Markdown:

1. Create `src/pages/page-name.md`
2. Add frontmatter:

```markdown
---
title: "Page Title"
layout: ~/layouts/Markdown.astro
---

# Page Title

Content in Markdown...
```

## Dynamic Routes

For pages with parameters:

1. Create `src/pages/blog/[slug].astro`
2. Access params:

```astro
---
import Layout from '../layouts/Layout.astro';

const { slug } = Astro.params;
---

<Layout title={slug}>
  <h1>{slug}</h1>
</Layout>
```

## Troubleshooting

### Page not appearing

- Check file is in `src/pages/`
- Verify file extension is `.astro` or `.md`
- Restart dev server
- Check for syntax errors

### Layout not working

- Verify Layout import path is correct
- Check Layout component exists
- Ensure title prop is provided

### Styling issues

- Use Tailwind classes
- Check responsive classes (`md:`, `lg:`)
- Verify color classes use JPMC brand colors

## Related Documentation

- [Project Structure Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Project-Structure)
- [Component API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Component-API)
- [Styling System Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Styling-System)

---

## How to Create a Component {#development--create-component}
## Quick Steps

1. Create file in `src/components/`
2. Define Props interface
3. Write component template
4. Style with Tailwind
5. Export and use

## Detailed Instructions

### Step 1: Create Component File

Create a new `.astro` file in `src/components/`:

**Naming:** Use PascalCase (e.g., `MyComponent.astro`)

```astro
---
// Component code here
---

<!-- Component template here -->
```

### Step 2: Define Props

Define what data the component accepts:

```astro
---
export interface Props {
  title: string;
  description?: string;
  children?: any;
}

const { title, description, children } = Astro.props;
---
```

### Step 3: Write Template

Add the HTML/JSX template:

```astro
---
export interface Props {
  title: string;
  description?: string;
}

const { title, description } = Astro.props;
---

<div class="bg-white p-6 rounded-lg shadow-md">
  <h3 class="text-xl font-semibold text-jpmc-dark mb-3">
    {title}
  </h3>
  {description && (
    <p class="text-gray-600">
      {description}
    </p>
  )}
</div>
```

### Step 4: Add Styling

Use Tailwind CSS classes:

```astro
<div class="bg-white p-6 rounded-lg shadow-md border-l-4 border-jpmc-red">
  <!-- Content -->
</div>
```

### Step 5: Use the Component

Import and use in pages:

```astro
---
import Layout from '../layouts/Layout.astro';
import MyComponent from '../components/MyComponent.astro';
---

<Layout title="Page">
  <MyComponent 
    title="Component Title"
    description="Component description"
  />
</Layout>
```

## Complete Example

### Component File: `src/components/FeatureCard.astro`

```astro
---
export interface Props {
  title: string;
  icon?: string;
  description?: string;
  href?: string;
}

const { title, icon, description, href } = Astro.props;
---

<div class="bg-white p-6 rounded-lg shadow-md border-l-4 border-jpmc-blue hover:shadow-lg transition-shadow">
  {icon && (
    <div class="text-4xl mb-4">{icon}</div>
  )}
  
  {href ? (
    <a href={href} class="block">
      <h3 class="text-xl font-semibold text-jpmc-dark mb-3 hover:text-jpmc-red transition-colors">
        {title}
      </h3>
    </a>
  ) : (
    <h3 class="text-xl font-semibold text-jpmc-dark mb-3">
      {title}
    </h3>
  )}
  
  {description && (
    <p class="text-gray-600">
      {description}
    </p>
  )}
</div>
```

### Using the Component

```astro
---
import Layout from '../layouts/Layout.astro';
import FeatureCard from '../components/FeatureCard.astro';
---

<Layout title="Features">
  <div class="grid md:grid-cols-3 gap-6">
    <FeatureCard 
      title="Feature 1"
      icon="🚀"
      description="Description here"
      href="/feature-1"
    />
    <FeatureCard 
      title="Feature 2"
      icon="⭐"
      description="Another description"
    />
  </div>
</Layout>
```

## Advanced Patterns

### Using Slots

Allow content to be passed in:

```astro
---
export interface Props {
  title: string;
}

const { title } = Astro.props;
---

<div class="card">
  <h3>{title}</h3>
  <div class="content">
    <slot />
  </div>
</div>
```

Usage:
```astro
<MyComponent title="Title">
  <p>Content goes in the slot</p>
</MyComponent>
```

### Conditional Rendering

```astro
---
export interface Props {
  showButton?: boolean;
  buttonText?: string;
}

const { showButton = false, buttonText = "Click" } = Astro.props;
---

<div>
  {showButton && (
    <button>{buttonText}</button>
  )}
</div>
```

### Default Values

```astro
---
export interface Props {
  size?: "sm" | "md" | "lg";
  color?: "blue" | "red" | "gold";
}

const { 
  size = "md", 
  color = "blue" 
} = Astro.props;

const sizeClasses = {
  sm: "text-sm",
  md: "text-base",
  lg: "text-lg"
};

const colorClasses = {
  blue: "text-jpmc-blue",
  red: "text-jpmc-red",
  gold: "text-jpmc-gold"
};
---

<div class={`${sizeClasses[size]} ${colorClasses[color]}`}>
  Content
</div>
```

## Best Practices

### 1. Single Responsibility

Each component should do one thing well:

```astro
<!-- ✅ Good: Focused component -->
<Button href="/link">Click</Button>

<!-- ❌ Bad: Too many responsibilities -->
<ButtonWithHeaderAndFooter href="/link">Click</Button>
```

### 2. Type Safety

Always define Props interface:

```astro
---
export interface Props {
  title: string;
  count?: number;
}
---
```

### 3. Use Semantic HTML

```astro
<article class="card">
  <header>
    <h2>{title}</h2>
  </header>
  <main>
    <slot />
  </main>
</article>
```

### 4. Follow Naming Conventions

- Files: `PascalCase.astro` (e.g., `Button.astro`)
- Props: `camelCase` (e.g., `fullWidth`, `borderColor`)

### 5. Document Props

Add comments for complex props:

```astro
---
export interface Props {
  /** Button text to display */
  label: string;
  /** URL to navigate to (optional) */
  href?: string;
  /** Button style variant */
  variant?: "primary" | "secondary";
}
---
```

## Testing Components

Test components by using them in pages:

1. Create a test page: `src/pages/component-test.astro`
2. Import and use your component
3. View at `http://localhost:4321/component-test`
4. Test different prop combinations

## Troubleshooting

### Component not rendering

- Check import path is correct
- Verify component file exists
- Check for syntax errors in component
- Ensure Props are defined correctly

### Props not working

- Verify Props interface matches usage
- Check prop names match exactly
- Ensure required props are provided
- Check TypeScript errors

### Styling issues

- Verify Tailwind classes are correct
- Check for typos in class names
- Ensure responsive classes are used correctly
- Test in different screen sizes

## Related Documentation

- [Component API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Component-API)
- [Component Patterns Explanation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Explanation-Component-Patterns)
- [Styling System Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Styling-System)

---

## How to Deploy Changes {#development--deploy-changes}
## Quick Answer

**Deployment is automatic!** When you push to the `main` branch, GitHub Actions automatically builds and deploys the site.

## How Deployment Works

1. You push changes to `main` branch
2. GitHub Actions detects the push
3. Builds the site (`npm run build`)
4. Runs tests
5. Deploys to GitHub Pages
6. Site is live in a few minutes

## Manual Deployment Steps

### Step 1: Make Your Changes

Make your code changes locally.

### Step 2: Test Locally

```bash
npm run build
npm run preview
```

Visit `http://localhost:4321` to verify everything works.

### Step 3: Run Tests

```bash
npm run test
```

Ensure all tests pass.

### Step 4: Commit and Push

```bash
git add .
git commit -m "Description of changes"
git push origin main
```

### Step 5: Wait for Deployment

- Check GitHub Actions tab for build status
- Usually takes 2-5 minutes
- Site updates automatically when complete

## Checking Deployment Status

### On GitHub

1. Go to repository
2. Click "Actions" tab
3. See latest workflow run
4. Green checkmark = deployed successfully
5. Red X = deployment failed

### Viewing Logs

Click on a workflow run to see:
- Build logs
- Test results
- Deployment status
- Any errors

## Deployment Configuration

Deployment is configured in `.github/workflows/` (if present) or via GitHub Pages settings.

The site is deployed to: `https://jpmcworkers.github.io`

## Troubleshooting

### Deployment Failed

**Check:**
1. GitHub Actions logs for errors
2. Build errors: `npm run build` locally
3. Test failures: `npm run test` locally
4. Syntax errors in code

**Common Issues:**
- Build errors (check `npm run build`)
- Test failures (fix failing tests)
- Configuration errors (check `astro.config.mjs`)

### Changes Not Appearing

**Wait:**
- Deployment takes 2-5 minutes
- GitHub Pages may cache (wait a bit longer)

**Check:**
- Verify changes are on `main` branch
- Check GitHub Actions shows successful deployment
- Hard refresh browser (Ctrl+Shift+R)

### Rollback Changes

If you need to revert:

```bash
git revert HEAD
git push origin main
```

Or revert to specific commit:

```bash
git revert <commit-hash>
git push origin main
```

## Pre-Deployment Checklist

Before pushing to `main`:

- [ ] Code works locally (`npm run dev`)
- [ ] Site builds successfully (`npm run build`)
- [ ] Tests pass (`npm run test`)
- [ ] Preview looks good (`npm run preview`)
- [ ] No console errors
- [ ] Links work correctly
- [ ] Responsive design works

## Branch Strategy

### Working on Features

1. Create feature branch:
```bash
git checkout -b feature/my-feature
```

2. Make changes and commit:
```bash
git add .
git commit -m "Add feature"
git push origin feature/my-feature
```

3. Create pull request on GitHub
4. After review, merge to `main`
5. Deployment happens automatically

### Direct to Main

For small fixes, you can push directly to `main`:

```bash
git checkout main
git pull
# Make changes
git add .
git commit -m "Fix typo"
git push origin main
```

## Related Documentation

- [Deployment Workflow Explanation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Explanation-Deployment-Workflow)
- [Deployment Config Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Deployment-Config)
- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)

---

## How to Fix Broken Links {#development--fix-broken-links}
## Quick Steps

1. Run link tests: `npm run test:links`
2. Identify broken links from test output
3. Fix the links
4. Re-run tests to verify

## Finding Broken Links

### Run Link Tests

```bash
npm run test:links
```

This will:
- Check all internal links
- Check external links
- Report any 404s or broken links

### Test Output

You'll see output like:

```
✓ All links work (5.2s)

Or

✗ Link validation (2.1s)
  Error: Link /broken-page returned 404
```

## Common Link Issues

### Internal Links

**Problem:** Link to non-existent page

```html
<a href="/non-existent-page">Link</a>
```

**Solution:** 
- Create the page, or
- Fix the link to point to correct page

### External Links

**Problem:** External site is down or URL changed

```html
<a href="https://example.com/old-page">Link</a>
```

**Solution:**
- Update URL if it moved
- Remove link if site is down
- Use archive.org link if needed

### Relative vs Absolute Paths

**Problem:** Incorrect path format

```html
<!-- ❌ Wrong -->
<a href="about">About</a>
<a href="./about">About</a>

<!-- ✅ Correct -->
<a href="/about">About</a>
```

## Fixing Links

### Step 1: Identify the Broken Link

From test output, note:
- Which page has the broken link
- What the broken URL is
- What it should link to

### Step 2: Find the Link in Code

Search for the broken URL:

```bash
# Search in files
grep -r "broken-url" src/
```

Or search in your editor.

### Step 3: Fix the Link

Update the link to correct URL:

```astro
<!-- Before -->
<a href="/old-page">Link</a>

<!-- After -->
<a href="/new-page">Link</a>
```

### Step 4: Verify Fix

```bash
npm run test:links
```

Should now pass.

## Link Validation Script

There's also a quick link check script:

```bash
npm run test:quick
```

This runs a faster check without full browser testing.

## Common Scenarios

### Page Moved

If a page was moved:

1. Update all links to new location
2. Or add redirect (if supported)

### External Site Down

Options:
1. Remove the link temporarily
2. Update to new URL if available
3. Use archive.org link
4. Add note that link is temporarily unavailable

### Typo in URL

Simply fix the typo:

```astro
<!-- Before -->
<a href="/abot">About</a>

<!-- After -->
<a href="/about">About</a>
```

## Preventing Broken Links

### Use Constants

Define URLs in constants:

```typescript
// src/config/links.ts
export const LINKS = {
  ABOUT: '/about',
  CONTACT: '/contact',
  JOIN: '/join-us',
} as const;
```

Use in components:

```astro
---
import { LINKS } from '../config/links';
---

<a href={LINKS.ABOUT}>About</a>
```

### Validate on Build

Tests run automatically on:
- Every push
- Every pull request
- Daily at 6 AM UTC

### Check Before Committing

```bash
npm run test:links
```

## Link Testing Details

### What Gets Tested

- All `<a href="">` links
- Internal links (same domain)
- External links (other domains)
- Navigation links
- Footer links

### What's Not Tested

- JavaScript-generated links
- Links behind authentication
- Links requiring specific state

## Troubleshooting

### Test Says Link is Broken But It Works

**Possible causes:**
- External site is slow (test timeout)
- Site requires specific headers
- Site blocks automated requests

**Solution:** Check manually, may be false positive.

### Link Works But Test Fails

**Check:**
- Is site built? (`npm run build`)
- Is preview server running?
- Is URL correct in test?

### Many Links Failing

**Check:**
- Site built correctly?
- Preview server running?
- Base URL correct in tests?

## Related Documentation

- [Testing Basics Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-01-Basics)
- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Run-Tests)
- [Testing Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-Reference)

---

## How to Modify Navigation {#development--modify-navigation}
## Quick Steps

1. Open `src/config/navigation.ts`
2. Find the navigation section
3. Add, modify, or remove items
4. Test navigation
5. Commit changes

## Navigation Structure

Navigation is configured in `src/config/navigation.ts`:

```typescript
export const navigationConfig: Record<string, NavigationItem[]> = {
  startHere: [...],
  join: [...],
  events: [...],
  // etc.
};
```

## Adding a Navigation Item

### Step 1: Choose the Section

Navigation is organized into sections:
- `startHere` - Main entry point
- `join` - Join/get involved
- `events` - News and events
- `learn` - Educational content
- `toolkit` - Organizer tools
- `media` - Media library
- `about` - About us

### Step 2: Add the Item

Add to the appropriate section:

```typescript
export const navigationConfig = {
  startHere: [
    {
      href: "/",
      label: "Start Here",
      description: "60-second explainer"
    },
    {
      href: "/new-page",  // Add new item
      label: "New Page",
      description: "Description of new page"
    }
  ],
  // ...
};
```

### Step 3: Navigation Item Properties

```typescript
{
  href: "/path",              // Required: URL path
  label: "Display Name",      // Required: Link text
  description?: string,        // Optional: Tooltip/description
  external?: boolean,          // Optional: External link
  disabled?: boolean,          // Optional: Disable link
  skipMobile?: boolean,        // Optional: Hide on mobile
}
```

## Modifying an Existing Item

### Change Link Text

```typescript
join: [
  {
    href: "/join-us",
    label: "Join / Get Involved",  // Change this
    description: "Updated description"
  }
]
```

### Change URL

```typescript
events: [
  {
    href: "/news",  // Changed from "/events"
    label: "Events & News",
  }
]
```

### Update Description

```typescript
toolkit: [
  {
    href: "/content",
    label: "Organizer Toolkit",
    description: "Updated description here"  // Change this
  }
]
```

## Removing a Navigation Item

Simply remove the item from the array:

```typescript
// Before
media: [
  {
    href: "/image",
    label: "Media Library"
  },
  {
    href: "/booklet",
    label: "Booklets"  // Remove this
  }
]

// After
media: [
  {
    href: "/image",
    label: "Media Library"
  }
]
```

## Adding a New Section

1. Add section to `navigationConfig`:

```typescript
export const navigationConfig = {
  // ... existing sections
  newSection: [
    {
      href: "/new",
      label: "New Section",
      description: "Description"
    }
  ]
};
```

2. Add to `getSidebarNavigation()` function:

```typescript
export function getSidebarNavigation(): NavigationSection[] {
  const items: NavigationItem[] = [
    ...navigationConfig.startHere,
    // ... existing sections
    ...navigationConfig.newSection,  // Add here
  ];
  // ...
}
```

## Examples

### Add External Link

```typescript
about: [
  {
    href: "https://example.com",
    label: "External Link",
    external: true  // Marks as external
  }
]
```

### Hide on Mobile

```typescript
learn: [
  {
    href: "/issues-and-resources",
    label: "Learn the Issues",
    skipMobile: true  // Hidden on mobile
  }
]
```

### Disable Link

```typescript
myth: [
  {
    href: "/myth-busting",
    label: "Myth Busting",
    disabled: true  // Disabled (grayed out)
  }
]
```

## Testing Navigation

1. Start dev server: `npm run dev`
2. Check sidebar navigation appears
3. Verify links work
4. Test on mobile (resize browser)
5. Check disabled/skipped items behave correctly

## Footer Navigation

Footer uses a subset of navigation:

```typescript
footer: [
  {
    href: "/mission",
    label: "About Us"
  },
  // ...
]
```

Update footer separately if needed.

## Troubleshooting

### Navigation not updating

- Restart dev server
- Clear browser cache
- Check for syntax errors in `navigation.ts`
- Verify TypeScript compiles

### Link not working

- Verify `href` path is correct
- Check page exists at that path
- Ensure no typos in path
- Test link in browser

### Item not appearing

- Check section is included in `getSidebarNavigation()`
- Verify `skipMobile` isn't hiding it
- Check `disabled` isn't set
- Ensure item is in correct section

## Related Documentation

- [Navigation Config Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Navigation-Config)
- [Project Structure Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference-Project-Structure)

---