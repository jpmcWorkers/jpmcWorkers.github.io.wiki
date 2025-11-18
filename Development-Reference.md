# Development Reference

## Table of Contents

- [Build Commands Reference](#development--build-commands)
- [Component API Reference](#development--component-api)
- [Content Schemas Reference](#development--content-schemas)
- [Deployment Configuration Reference](#development--deployment-config)
- [Navigation Configuration Reference](#development--navigation-config)
- [Project Structure Reference](#development--project-structure)
- [Styling System Reference](#development--styling-system)

---

## Build Commands Reference {#development--build-commands}
## Development

```bash
npm run dev
```

Start development server at `http://localhost:4321/`

## Build

```bash
npm run build
```

Build site for production to `dist/` directory.

## Preview

```bash
npm run preview
```

Preview production build locally.

## Testing

```bash
npm run test              # Run all tests
npm run test:ui           # Interactive UI mode
npm run test:headed       # Visible browser
npm run test:debug        # Debug mode
npm run test:links        # Link validation only
npm run test:report       # View test reports
npm run test:quick        # Quick link check
```

## Deployment

```bash
npm run deploy
```

Builds for production (same as `npm run build`).

## Related Documentation

- [How to Run Tests](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Testing-How-to-Run-Tests)
- [How to Deploy Changes](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-How-to-Deploy-Changes)

---

## Component API Reference {#development--component-api}

**Astro Documentation:** [Components Guide](https://docs.astro.build/en/basics/astro-components/) | [Component Props](https://docs.astro.build/en/basics/astro-components/#component-props)
## Button Component

**File:** `src/components/Button.astro`

### Props

```typescript
interface Props {
  style?: "primary" | "secondary" | "tertiary" | "fabulous";
  color?: "blue" | "red" | "gold" | "gray" | "destructive" | "success" | "warning";
  size?: "sm" | "md" | "lg" | "xl" | "2xl";
  fullWidth?: boolean;
  loading?: boolean;
  href?: string;
  target?: string;
  rel?: string;
  download?: boolean;
  children: any;
}
```

### Usage

```astro
<Button href="/join-us" style="primary" color="blue">
  Join Us
</Button>
```

## Card Component

**File:** `src/components/Card.astro`

### Props

```typescript
interface Props {
  title: string;
  description: string;
  link?: string;
  linkText?: string;
  borderColor?: "cyan" | "gold" | "blue" | "gray" | "red" | "green" | "purple" | "orange" | "pink" | "brown" | "teal" | "indigo" | "violet" | "lime";
  badges?: Array<{ text: string; color: string; bgColor: string }>;
  date?: string;
  hoverColor?: string;
  external?: boolean;
}
```

### Usage

```astro
<Card 
  title="Card Title"
  description="Card description"
  link="/page"
  borderColor="blue"
/>
```

## Layout Component

**File:** `src/layouts/Layout.astro`

### Props

```typescript
interface Props {
  title: string;
  description?: string;
}
```

### Usage

```astro
<Layout title="Page Title" description="Page description">
  <!-- Page content -->
</Layout>
```

## SocialLinks Component

**File:** `src/components/SocialLinks.astro`

### Props

```typescript
interface Props {
  title?: string;
  links?: SocialLink[];
  variant?: "sidebar" | "footer" | "contact";
  className?: string;
}
```

### Usage

```astro
<SocialLinks variant="sidebar" />
```

## Related Documentation

- [How to Create a Component](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-How-to-Create-Component)
- [Component Patterns Explanation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-component-patterns)

---

## Content Schemas Reference {#development--content-schemas}
## Newsletters Collection

**Location:** `src/pages/newsletters/*.md`

### Schema

```typescript
{
  title: string;                    // Required
  date: Date;                       // Required (coerced from string)
  version?: string;                 // Optional
  author?: string;                  // Optional
  description?: string;             // Optional
  excerpt?: string;                 // Optional
  featured?: boolean;               // Optional, default: false
}
```

### Example

```markdown
---
title: "December 2025 Newsletter"
date: 2025-12-01
version: "1.0"
author: "JWA Team"
description: "Monthly newsletter"
excerpt: "Short excerpt"
featured: true
layout: ~/layouts/Markdown.astro
---
```

## Resources Collection

**Location:** `src/pages/content/*.md`

### Schema

```typescript
{
  title: string;                    // Required
  description?: string;             // Optional
  order?: number;                   // Optional
  tags?: string[];                  // Optional, default: []
}
```

### Example

```markdown
---
title: "Q&A"
description: "Frequently asked questions"
order: 1
tags: ["faq", "education"]
layout: ~/layouts/Markdown.astro
---
```

## Images Collection

**Location:** `public/images/`

### Schema

```typescript
{
  name: string;
  file: string;
  preview?: string | null;
  type: "png" | "jpg" | "jpeg" | "webp" | "gif" | "pdf" | "zip" | "mp4";
  isFolder: boolean;
  width?: number;
  height?: number;
  previewWidth?: number;
  previewHeight?: number;
}
```

## Booklets Collection

**Location:** `public/booklets/`

### Schema

```typescript
{
  name: string;
  file: string;
  preview?: string | null;
  type: "png" | "jpg" | "jpeg" | "webp" | "gif" | "pdf" | "zip" | "mp4";
  isFolder: boolean;
  width?: number;
  height?: number;
  previewWidth?: number;
  previewHeight?: number;
}
```

## Querying Collections

**See Also:** [Astro Content Collections API](https://docs.astro.build/en/reference/api-reference/#getcollection) | [Content Collections Guide](https://docs.astro.build/en/guides/content-collections/)

### Get All Items

```typescript
const items = await getCollection('collectionName');
```

**See:** [`getCollection()` API](https://docs.astro.build/en/reference/api-reference/#getcollection)

### Filter Items

```typescript
const filtered = await getCollection('collectionName', ({ data }) => {
  return data.featured === true;
});
```

**See:** [Filtering Collections](https://docs.astro.build/en/reference/api-reference/#getcollection)

### Get Single Item

```typescript
const item = await getEntry('collectionName', 'item-id');
```

**See:** [`getEntry()` API](https://docs.astro.build/en/reference/api-reference/#getentry)

## Related Documentation

- [Content Collections Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-04-Content-Collections)
- [Content Collections Explained](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#content-collections-explained)

**Astro Documentation:** [Content Collections Guide](https://docs.astro.build/en/guides/content-collections/)

---

## Deployment Configuration Reference {#development--deployment-config}
## Deployment Platform

**GitHub Pages** - Static site hosting

## Deployment Method

**Automatic** - Deploys on push to `main` branch via GitHub Actions

## Build Output

- Output directory: `dist/`
- Site URL: `https://jpmcworkers.github.io`

## Configuration

- Static site generation (`output: 'static'` in [`astro.config.mjs`](https://docs.astro.build/en/reference/configuration-reference/))
- No server-side rendering
- All content pre-rendered at build time

## Related Documentation

- [How to Deploy Changes](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-How-to-Deploy-Changes)
- [Deployment Workflow Explanation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-deployment-workflow)

---

## Navigation Configuration Reference {#development--navigation-config}
## File Location

`src/config/navigation.ts`

## Navigation Structure

```typescript
export const navigationConfig: Record<string, NavigationItem[]> = {
  startHere: NavigationItem[],
  join: NavigationItem[],
  events: NavigationItem[],
  learn: NavigationItem[],
  toolkit: NavigationItem[],
  media: NavigationItem[],
  myth: NavigationItem[],
  about: NavigationItem[],
  footer: NavigationItem[],
};
```

## NavigationItem Interface

```typescript
interface NavigationItem {
  href: string;              // Required: URL path
  label: string;             // Required: Display text
  description?: string;      // Optional: Tooltip/description
  external?: boolean;        // Optional: External link flag
  disabled?: boolean;        // Optional: Disable link
  skipMobile?: boolean;      // Optional: Hide on mobile
}
```

## Navigation Sections

### startHere

Main entry point navigation.

### join

Join/get involved section.

### events

News and events section.

### learn

Educational content section.

### toolkit

Organizer toolkit section.

### media

Media library section.

### myth

Myth busting section (currently disabled).

### about

About us section.

### footer

Footer quick links (subset of main navigation).

## Helper Functions

### getSidebarNavigation()

Returns navigation formatted for sidebar display.

### isActiveLink(currentPath, linkHref)

Checks if a link is currently active.

## Related Documentation

- [How to Modify Navigation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-How-to-Modify-Navigation)

---

## Project Structure Reference {#development--project-structure}
## Directory Structure

```
workers.github.io/
├── src/                    # Source code
│   ├── components/         # Reusable UI components
│   ├── layouts/            # Page layouts
│   ├── pages/              # Website pages ([file-based routing](https://docs.astro.build/en/basics/astro-pages/#file-based-routing))
│   │   ├── content/        # Resource pages (Markdown)
│   │   ├── newsletters/    # Newsletter files (Markdown)
│   │   └── api/            # API endpoints (if any)
│   ├── content/            # [Content collection](https://docs.astro.build/en/guides/content-collections/) configs
│   ├── config/             # Configuration files
│   ├── data/               # Data files
│   ├── styles/             # Global styles
│   ├── utils/              # Utility functions
│   └── img/                # Source images
├── public/                 # Static assets (served as-is)
│   ├── images/             # Media library images
│   ├── booklets/           # Booklet PDFs/images
│   └── img/                # Static images
├── docs/                   # Documentation
├── tests/                  # Test files
├── scripts/                # Build scripts
├── astro.config.mjs        # Astro configuration
├── package.json            # Dependencies and scripts
└── tsconfig.json           # TypeScript configuration
```

## Key Directories

### `src/components/`

Reusable [Astro components](https://docs.astro.build/en/basics/astro-components/):

**See Also:** [Astro Components Guide](https://docs.astro.build/en/basics/astro-components/) | [Component Props](https://docs.astro.build/en/basics/astro-components/#component-props) | [Slots](https://docs.astro.build/en/basics/astro-components/#slots)

- `Button.astro` - Button component
- `Card.astro` - Card component
- `Layout.astro` - Main layout wrapper
- etc.

### `src/pages/`

**Astro Documentation:** [File-based Routing](https://docs.astro.build/en/basics/astro-pages/#file-based-routing) | [Dynamic Routes](https://docs.astro.build/en/core-concepts/routing/#dynamic-routes) | [Page Layouts](https://docs.astro.build/en/basics/astro-pages/#layouts)

File-based routing:
- `index.astro` → `/`
- `about.astro` → `/about`
- `blog/index.astro` → `/blog`
- `blog/[slug].astro` → `/blog/any-slug`

### `src/pages/content/`

Resource pages (Markdown):
- `qa.md` → `/content/qa`
- `mission.md` → `/content/mission`

### `src/pages/newsletters/`

Newsletter files (Markdown):
- `2025-05.md` → `/newsletters/2025-05`

### `public/`

Static assets served directly:
- Files in `public/` are accessible at root
- `public/images/logo.png` → `/images/logo.png`

## File Types

### `.astro` Files

**Astro Documentation:** [Astro Components](https://docs.astro.build/en/basics/astro-components/) | [Component Syntax](https://docs.astro.build/en/basics/astro-components/#component-script) | [Template Syntax](https://docs.astro.build/en/basics/astro-components/#component-template)

Astro component/page files:
- Frontmatter (JavaScript/TypeScript)
- Template (HTML/JSX)

### `.md` Files

Markdown content files:
- Frontmatter (YAML)
- Markdown content

### `.ts` / `.tsx` Files

TypeScript files:
- Utilities
- Configuration
- Type definitions

## Configuration Files

### [`astro.config.mjs`](https://docs.astro.build/en/reference/configuration-reference/)

**See Also:** [Configuration Reference](https://docs.astro.build/en/reference/configuration-reference/) | [Integrations](https://docs.astro.build/en/guides/integrations-guide/)

Astro framework configuration:
- Output mode (static)
- Integrations
- Build settings

### `package.json`

Project metadata:
- Dependencies
- Scripts
- Project info

### `tsconfig.json`

TypeScript configuration:
- Compiler options
- Path aliases
- Type definitions

## Related Documentation

- [Component API Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--component-api)
- [Content Schemas Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--content-schemas)
- [Build Commands Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Reference#development--build-commands)

---

## Styling System Reference {#development--styling-system}
## [Tailwind CSS](https://tailwindcss.com/docs)

This project uses [Tailwind CSS](https://tailwindcss.com/docs) v4 for styling.

## JPMC Brand Colors

### Blue (Primary)

- `jpmc-blue-50` through `jpmc-blue-950`
- Primary brand color
- Usage: Primary actions, links, headers

### Red (Secondary)

- `jpmc-red-50` through `jpmc-red-950`
- Secondary brand color
- Usage: Accents, important elements

### Gold (Accent)

- `jpmc-gold-50` through `jpmc-gold-950`
- Accent color
- Usage: Highlights, special elements

## Common Utility Classes

**Tailwind Documentation:** [Utility Classes Reference](https://tailwindcss.com/docs/utility-first) | [All Utilities](https://tailwindcss.com/docs)

### Spacing

**See:** [Spacing Documentation](https://tailwindcss.com/docs/padding) | [Margin](https://tailwindcss.com/docs/margin)

- `p-{size}` - Padding
- `m-{size}` - Margin
- `px-{size}` - Horizontal padding
- `py-{size}` - Vertical padding

### Colors

**See:** [Colors Documentation](https://tailwindcss.com/docs/customizing-colors)

- `bg-{color}` - Background color
- `text-{color}` - Text color
- `border-{color}` - Border color

### Typography

**See:** [Typography Documentation](https://tailwindcss.com/docs/font-size) | [Font Weight](https://tailwindcss.com/docs/font-weight)

- `text-{size}` - Font size
- `font-{weight}` - Font weight
- `text-{align}` - Text alignment

### Layout

**See:** [Flexbox](https://tailwindcss.com/docs/flex) | [Grid](https://tailwindcss.com/docs/grid-template-columns) | [Container](https://tailwindcss.com/docs/container)

- `flex` - Flexbox
- `grid` - Grid layout
- `container` - Container
- `mx-auto` - Center horizontally

### Responsive

**See:** [Responsive Design](https://tailwindcss.com/docs/responsive-design) | [Breakpoints](https://tailwindcss.com/docs/responsive-design#breakpoints)

- `md:` - Tablet and up
- `lg:` - Desktop and up
- `xl:` - Large desktop and up

## Custom Classes

Defined in `src/styles/global.css`:
- JPMC brand colors
- Custom theme configuration

## Related Documentation

- [Styling with Tailwind Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-05-Styling-with-Tailwind)
- [Styling Approach Explanation](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Development-Guide#development-explanation-styling-approach)

---