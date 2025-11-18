# Content Guide

## Table of Contents

- [Brand Guidelines](#content-explanation-brand-lines)
- [Content Organization](#content-explanation-content-organization)
- [Content Workflow](#content-explanation-content-workflow)

---

## Brand Guidelines {#content-explanation-brand-lines}
## Brand Voice

### Tone

- Professional but approachable
- Clear and direct
- Supportive and inclusive

### Writing Style

- Use clear, simple language
- Avoid jargon when possible
- Be respectful and inclusive

## Content Guidelines

### Headlines

- Clear and descriptive
- Action-oriented when appropriate
- Include relevant keywords

### Body Text

- Break up long paragraphs
- Use headings for structure
- Include calls to action

### Links

- Use descriptive link text
- Verify links work
- Use internal links when relevant

## Visual Guidelines

### Images

- Use appropriate formats
- Optimize file sizes
- Include descriptive alt text

### Formatting

- Use consistent heading levels
- Use lists for multiple items
- Break up long content

## Related Documentation

- [Formatting Content Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-04-Formatting-Content)
- [Image Guidelines Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--image-guidelines)

---

## Content Organization {#content-explanation-content-organization}
## How Content is Organized

### By Type

Content organized by type:
- **Newsletters** - `src/pages/newsletters/`
- **Resources** - `src/pages/content/`
- **Images** - `public/images/`
- **Booklets** - `public/booklets/`

### By Purpose

Each type serves a purpose:
- **Newsletters** - Monthly updates
- **Resources** - Educational content
- **Images** - Visual assets
- **Booklets** - Downloadable materials

## File Naming

### Newsletters

Date-based: `YYYY-MM.md`

### Resources

Descriptive: `kebab-case.md`

### Images

Descriptive: `descriptive-name.png`

## Why This Organization?

- **Easy to Find** - Clear location for each type
- **Consistent** - Predictable file locations
- **Scalable** - Easy to add more content

## Related Documentation

- [File Naming Conventions Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference-File-Naming-Conventions)
- [Content Types Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--content-types)

---

## Content Workflow {#content-explanation-content-workflow}
## How Content Flows

### 1. Create Content

- Write Markdown files
- Add frontmatter
- Save to appropriate directory

### 2. Commit Changes

- Commit to Git
- Push to repository

### 3. Automatic Build

- GitHub Actions builds site
- Content validated
- Site generated

### 4. Deployment

- Built site deployed
- Live in 2-5 minutes

## Content Types

### Newsletters

Monthly updates in `src/pages/newsletters/`

### Resources

Informational pages in `src/pages/content/`

### Images

Media files in `public/images/`

### Booklets

PDFs in `public/booklets/`

## Workflow Best Practices

- Write content in Markdown
- Use proper frontmatter
- Test locally if possible
- Commit with clear messages
- Wait for deployment

## Related Documentation

- [Content Organization](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Guide#content-explanation-content-organization)
- [Adding a Newsletter Tutorial](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-02-Adding-Newsletter)

---