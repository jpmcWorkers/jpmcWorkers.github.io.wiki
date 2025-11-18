# Content Reference

## Table of Contents

- [Content Types Reference](#content--content-types)
- [Frontmatter Schemas Reference](#content--frontmatter-schemas)
- [Image Guidelines Reference](#content--image-guidelines)

**See Also:**
- [File Naming Conventions Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-File-Naming-Conventions)
- [Markdown Syntax Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-Markdown-Syntax)

---

## Content Types Reference {#content--content-types}
## Newsletters

Monthly newsletter updates.

**Location:** `src/pages/newsletters/`
**Format:** `YYYY-MM.md`
**Display:** `/newsletters` page

## Resources

Informational resource pages.

**Location:** `src/pages/content/`
**Format:** `kebab-case.md`
**Display:** `/content` page

## Images

Media library images.

**Location:** `public/images/`
**Format:** Various image formats
**Display:** `/image` page

## Booklets

Printable booklets and PDFs.

**Location:** `public/booklets/`
**Format:** PDF or images in folders
**Display:** `/booklet` page

## Related Documentation

- [Adding a Newsletter Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-02-Adding-Newsletter)
- [Adding Resources Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-03-Adding-Resources)
- [File Naming Conventions Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-File-Naming-Conventions)

---

## Frontmatter Schemas Reference {#content--frontmatter-schemas}
## Newsletters

**Location:** `src/pages/newsletters/*.md`

### Required Fields

- `title` (string) - Newsletter title
- `date` (date) - Publication date (YYYY-MM-DD)
- `layout` (string) - Always `~/layouts/Markdown.astro`

### Optional Fields

- `version` (string) - Version number, usually "1.0"
- `author` (string) - Author name(s)
- `description` (string) - Meta description for SEO
- `excerpt` (string) - Short summary for listing page
- `featured` (boolean) - Feature on homepage (default: false)

### Example

```markdown
---
title: "December 2025 Newsletter - Year in Review"
date: 2025-12-01
version: "1.0"
author: "JWA Team"
description: "A look back at 2025"
excerpt: "2025 was a year of growth and progress."
featured: true
layout: ~/layouts/[Markdown](https://www.markdownguide.org/).astro
---
```

## Resources

**Location:** `src/pages/content/*.md`

### Required Fields

- `title` (string) - Page title
- `layout` (string) - Always `~/layouts/Markdown.astro`

### Optional Fields

- `description` (string) - Brief description
- `order` (number) - Sort order (lower = appears first)
- `tags` (array) - Array of tags: `["tag1", "tag2"]`

### Example

```markdown
---
title: "Workplace Rights FAQ"
description: "Common questions about worker rights"
order: 5
tags: ["rights", "faq", "legal"]
layout: ~/layouts/[Markdown](https://www.markdownguide.org/).astro
---
```

## Related Documentation

- [Adding a Newsletter Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-02-Adding-Newsletter)
- [Adding Resources Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-03-Adding-Resources)

---

## Image Guidelines Reference {#content--image-guidelines}
## Supported Formats

- PNG (recommended for graphics)
- JPG/JPEG (for photos)
- WebP (modern format)
- GIF (for animations)

## File Sizes

- Small images: < 100KB
- Medium images: < 500KB
- Large images: < 1MB (when possible)

## Dimensions

- Posters: 1500x750px or similar
- Logos: 200x200px or similar
- Photos: Optimize to reasonable size

## Optimization

Optimize images before uploading:
- Use compression tools
- Choose appropriate format
- Resize if needed

## Alt Text

Always include descriptive alt text:

```markdown
![Description of image content](/images/path.png)
```

## Related Documentation

- [How to Add Images](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-How-to-Add-Images)
- [Markdown Syntax Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-Markdown-Syntax)
- [Formatting Content Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-04-Formatting-Content)

---