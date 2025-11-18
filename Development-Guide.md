# Development Guide

## Table of Contents

- [Architecture Overview](#development-explanation-architecture-overview)
- [Component Patterns](#development-explanation-component-patterns)
- [Content Collections Explained](#development-explanation-content-collections)
- [Deployment Workflow](#development-explanation-deployment-workflow)
- [Styling Approach](#development-explanation-styling-approach)
- [Why Astro?](#development-explanation-why-astro)

---

## Architecture Overview {#development-explanation-architecture-overview}
## High-Level Architecture

This is a **static site** built with **Astro**, deployed to **GitHub Pages**.

## Key Technologies

- **Astro** - Web framework (static site generation)
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Playwright** - Testing
- **GitHub Pages** - Hosting

## Architecture Decisions

### Static Site Generation

**Why:** Fast, secure, cost-effective for content-heavy sites.

**How:** All pages pre-rendered at build time, served as static HTML.

### Astro Framework

**Why:** Perfect for content sites, component-based, fast by default.

**How:** File-based routing, component islands, content collections.

### Content Collections

**Why:** Type-safe, organized content management.

**How:** Zod schemas validate content, TypeScript provides autocomplete.

### Tailwind CSS

**Why:** Rapid development, consistent design, small bundle size.

**How:** Utility-first CSS, custom JPMC brand colors.

## Project Structure

See [Project Structure Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--project-structure)

## Data Flow

1. **Content** → Markdown files in `src/pages/`
2. **Collections** → Validated by schemas in `src/content/config.ts`
3. **Pages** → Query collections, render with components
4. **Build** → Static HTML generated
5. **Deploy** → Served from GitHub Pages

## Component Architecture

- **Layouts** - Page wrappers (header, footer, sidebar)
- **Components** - Reusable UI pieces
- **Pages** - Route handlers
- **Content** - Markdown files

## Related Documentation

- [Why Astro?](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-why-astro)
- [Content Collections Explained](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-content-collections)
- [Component Patterns](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-component-patterns)

---

## Component Patterns {#development-explanation-component-patterns}
## Component Design Principles

### Single Responsibility

Each component does one thing well:
- `Button` - Renders buttons
- `Card` - Displays card content
- `Layout` - Wraps pages

### Reusability

Components are reusable across pages:
- Consistent styling
- Flexible props
- Composable

### Type Safety

TypeScript interfaces define props:
- Catch errors early
- Autocomplete in editors
- Self-documenting

## Common Patterns

### Props with Defaults

```typescript
const { size = "md", color = "blue" } = Astro.props;
```

### Conditional Rendering

```astro
{href ? (
  <a href={href}>Link</a>
) : (
  <div>No link</div>
)}
```

### Slots for Content

```astro
<div>
  <slot />
</div>
```

## Component Hierarchy

- **Layouts** - Top level (header, footer)
- **Pages** - Route handlers
- **Components** - Reusable UI pieces

## Related Documentation

- [Your First Component Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-03-Your-First-Component)
- [Component API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--component-api)

---

## Content Collections Explained {#development-explanation-content-collections}
## What Are Content Collections?

Content collections are Astro's way of managing structured content with type safety.

## How They Work

1. **Define Schema** - Use Zod to define content structure
2. **Load Content** - Astro loads files matching pattern
3. **Validate** - Content validated against schema
4. **Type Safety** - TypeScript knows content structure
5. **Query** - Simple API to get and filter content

## Benefits

### Type Safety

TypeScript knows what fields exist:
```typescript
const newsletter = await getEntry('newsletters', '2025-05');
newsletter.data.title  // ✅ TypeScript knows this exists
newsletter.data.invalid // ❌ TypeScript error
```

### Validation

Invalid content caught at build time:
- Missing required fields
- Wrong field types
- Invalid data

### Organization

Content grouped logically:
- Newsletters in one collection
- Resources in another
- Images in another

### Easy Querying

Simple API to get content:
```typescript
const newsletters = await getCollection('newsletters');
const featured = await getCollection('newsletters', ({ data }) => 
  data.featured === true
);
```

## Our Collections

- **Newsletters** - Monthly updates
- **Resources** - Informational pages
- **Images** - Media library
- **Booklets** - PDF collections

## Related Documentation

- [Content Collections Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-04-Content-Collections)
- [Content Schemas Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--content-schemas)

---

## Deployment Workflow {#development-explanation-deployment-workflow}
## How Deployment Works

### Automatic Deployment

1. **Push to Main** - Changes pushed to `main` branch
2. **GitHub Actions** - Workflow triggered automatically
3. **Build** - Site built with `npm run build`
4. **Test** - Tests run to verify everything works
5. **Deploy** - Built site deployed to GitHub Pages
6. **Live** - Site updates in 2-5 minutes

## Deployment Platform

**GitHub Pages** - Free static site hosting:
- Serves static HTML/CSS/JS
- No server-side code
- Fast CDN delivery

## Build Process

1. Install dependencies
2. Build site (`npm run build`)
3. Run tests
4. Deploy `dist/` directory

## Static Site Generation

All pages pre-rendered at build time:
- No server needed
- Fast page loads
- Secure (no server vulnerabilities)

## Related Documentation

- [How to Deploy Changes](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-How-to-Deploy-Changes)
- [Deployment Config Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--deployment-config)

---

## Styling Approach {#development-explanation-styling-approach}
## Why Tailwind CSS?

### Utility-First

Write styles directly in HTML:
```html
<div class="bg-white p-6 rounded-lg shadow-md">
```

### Consistent Design

Pre-defined spacing, colors, and sizes ensure consistency.

### Small Bundle Size

Only used classes are included in final CSS.

### Rapid Development

No context switching between HTML and CSS files.

## JPMC Brand Colors

Custom color palette defined in `src/styles/global.css`:
- Blue (primary)
- Red (secondary)
- Gold (accent)

## Design System

### Spacing Scale

Consistent spacing: `p-4`, `p-6`, `p-8`, etc.

### Typography Scale

Consistent text sizes: `text-sm`, `text-base`, `text-lg`, etc.

### Color System

Brand colors with shades: `jpmc-blue-50` through `jpmc-blue-950`

## Responsive Design

Mobile-first approach:
- Base styles for mobile
- `md:` for tablet
- `lg:` for desktop

## Related Documentation

- [Styling with Tailwind Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-05-Styling-with-Tailwind)
- [Styling System Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--styling-system)

---

## Why Astro? {#development-explanation-why-astro}
## Why Astro Was Chosen

Astro is perfect for this content-heavy website because:

### 1. Fast by Default

- Ships zero JavaScript by default
- Only adds interactivity where needed
- Perfect for content sites

### 2. Content-Focused

- Great for blogs, documentation, content sites
- Built-in content collections
- Markdown support

### 3. Component-Based

- Use any framework (React, Vue, or plain HTML)
- Component islands architecture
- Mix and match as needed

### 4. Developer Experience

- TypeScript support
- File-based routing
- Great tooling

### 5. Static Site Generation

- Perfect for GitHub Pages
- Fast builds
- Secure (no server)

## Benefits for This Project

- **Content Management** - Collections make content type-safe
- **Performance** - Static HTML is fast
- **Simplicity** - No complex build setup
- **Flexibility** - Can add interactivity when needed

## Related Documentation

- [Architecture Overview](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-architecture-overview)
- [Content Collections Explained](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-content-collections)

---