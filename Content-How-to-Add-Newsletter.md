# How to Add Newsletter

## Quick Steps

1. Create new file: `src/pages/newsletters/YYYY-MM.md`
2. Add frontmatter
3. Write content in Markdown
4. Commit and push
5. Verify on site

## Step 1: Create the Newsletter File

**File Naming:** Newsletter files are named by date: `YYYY-MM.md`

Examples:
- `2025-12.md` - December 2025 newsletter
- `2026-01.md` - January 2026 newsletter

**Location:** `src/pages/newsletters/`

**On GitHub:**
1. Go to `src/pages/newsletters/`
2. Click "Add file" → "Create new file"
3. Name it `2025-12.md` (or your date)

**Locally:**
1. Create a new file: `src/pages/newsletters/2025-12.md`
2. Open it in your editor

## Step 2: Add Frontmatter

Every newsletter needs frontmatter (metadata at the top). Here's the template:

```markdown
---
title: "December 2025 Newsletter - Your Title Here"
date: 2025-12-01
version: "1.0"
author: "JWA Team"
description: "Brief description of the newsletter content"
excerpt: "Short excerpt that appears on the newsletters listing page"
featured: false
layout: ~/layouts/Markdown.astro
---
```

### Frontmatter Fields Explained

- **title** (required) - Full title of the newsletter
- **date** (required) - Publication date (YYYY-MM-DD format)
- **version** (optional) - Version number, usually "1.0"
- **author** (optional) - Author name(s)
- **description** (optional) - Meta description for SEO
- **excerpt** (optional) - Short summary shown on listing page
- **featured** (optional) - Set to `true` to feature on homepage
- **layout** (required) - Always use `~/layouts/Markdown.astro`

## Step 3: Write the Content

After the frontmatter, write your newsletter content in Markdown:

```markdown
---
title: "December 2025 Newsletter - Year in Review"
date: 2025-12-01
layout: ~/layouts/Markdown.astro
---

# Happy December!

Welcome to the December newsletter! This month we're looking back at everything we accomplished in 2025.

## Major Accomplishments

- Organized our first major event
- Grew membership by 200%
- Published 12 newsletters
- Launched new resources section

**Thank you** for being part of this movement!

-- The JWA Team
```

## Step 4: Save and Commit

**On GitHub:**
1. Scroll to bottom
2. Write commit message: "Add December 2025 newsletter"
3. Click "Commit new file"

**Locally:**
```bash
git add src/pages/newsletters/2025-12.md
git commit -m "Add December 2025 newsletter"
git push
```

## Step 5: Verify

After your newsletter is merged:

1. Wait a few minutes for the site to rebuild
2. Visit `https://jpmcworkers.com/newsletters`
3. Your newsletter should appear at the top (newest first)
4. Click on it to view the full content

## Troubleshooting

**Newsletter doesn't appear:**
- Check the date format: `YYYY-MM-DD`
- Verify the file is in `src/pages/newsletters/`
- Make sure frontmatter is correct (between `---` lines)
- Wait a few minutes for the site to rebuild

**Date sorting is wrong:**
- Ensure date is in `YYYY-MM-DD` format
- Check for typos in the date field

**Formatting looks wrong:**
- Check Markdown syntax
- Make sure headings use `#` correctly
- Verify lists use `-` or numbers correctly

## Related Documentation

- [Adding a Newsletter Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-02-Adding-Newsletter) - Detailed step-by-step guide
- [Frontmatter Schemas Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--frontmatter-schemas)
- [Markdown Syntax Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-Markdown-Syntax)

