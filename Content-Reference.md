# Reference Reference

## Table of Contents

- [Content Types Reference](#content--content-types)
- [File Naming Conventions Reference](#content--file-naming)
- [Frontmatter Schemas Reference](#content--frontmatter-schemas)
- [Image Guidelines Reference](#content--image-guidelines)
- [Markdown Syntax Reference](#content--markdown-syntax)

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

- [Adding a Newsletter Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Create#creating-newsletters)
- [Adding Resources Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Create#creating-resources)

---

## File Naming Conventions Reference {#content--file-naming}
## Newsletters

**Format:** `YYYY-MM.md`

**Examples:**
- `2025-12.md` - December 2025
- `2026-01.md` - January 2026

**Location:** `src/pages/newsletters/`

## Resources

**Format:** `kebab-case.md`

**Examples:**
- `qa.md`
- `mission.md`
- `rto-petition-status.md`

**Location:** `src/pages/content/`

## Images

**Format:** `descriptive-name.png` (or `.jpg`, `.webp`)

**Examples:**
- `pizza-party-poster.png`
- `newsletter-header-dec-2025.png`

**Location:** `public/images/`

## Booklets

**Format:** Folder with descriptive name, containing PDF/image

**Examples:**
- `right-to-union/Right-to-Union.pdf`
- `organizing-guide/organizing-guide.pdf`

**Location:** `public/booklets/`

## Best Practices

- Use lowercase
- Use hyphens for spaces
- Be descriptive
- Keep names concise

## Related Documentation

- [Content Types Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-Content-Types)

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

- [Adding a Newsletter Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Create#creating-newsletters)
- [Adding Resources Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Create#creating-resources)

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

- [How to Add Images](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Create#adding-images)

---

## Markdown Syntax Reference {#content--markdown-syntax}

**Official Documentation:** [Markdown Guide](https://www.markdownguide.org/) | [Basic Syntax](https://www.markdownguide.org/basic-syntax/) | [Extended Syntax](https://www.markdownguide.org/extended-syntax/)
## Headings

**See:** [Markdown Headings](https://www.markdownguide.org/basic-syntax/#headings)

```markdown
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
```

## Text Formatting

**See:** [Markdown Text Formatting](https://www.markdownguide.org/basic-syntax/#emphasis)

```markdown
**bold** or __bold__
*italic* or _italic_
***bold and italic***
~~strikethrough~~
`inline code`
```

## Lists

### Unordered

```markdown
- Item 1
- Item 2
  - Sub-item
```

### Ordered

```markdown
1. First
2. Second
3. Third
```

## Links

**See:** [Markdown Links](https://www.markdownguide.org/basic-syntax/#links)

```markdown
[Link text](https://example.com)
[Internal link](/path)
```

## Images

**See:** [Markdown Images](https://www.markdownguide.org/basic-syntax/#images)

```markdown
![Alt text](/images/path.png)
```

## Code Blocks

````markdown
```language
code here
```
````

## Blockquotes

```markdown
> Quote text
> Multiple lines
```

## Tables

**See:** [Markdown Tables](https://www.markdownguide.org/extended-syntax/#tables)

```markdown
| Column 1 | Column 2 |
|----------|----------|
| Data     | Data     |
```

## Horizontal Rules

```markdown
---
```

## Related Documentation

- [Formatting Content Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Create#formatting-content)

---