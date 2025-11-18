# Creating Content

**Type:** Guide  
**Audience:** Content Editors  
**Prerequisites:** Basic computer skills, GitHub account

This guide covers everything you need to create content for the JPMC Workers Alliance website, including newsletters, resources, images, booklets, and formatting.

## Table of Contents

1. [Setup](#setup)
2. [Creating Newsletters](#creating-newsletters)
3. [Creating Resources](#creating-resources)
4. [Adding Images](#adding-images)
5. [Creating Booklets](#creating-booklets)
6. [Formatting Content](#formatting-content)

---

## Setup

### Two Ways to Edit Content

You can edit content in two ways:

#### Option 1: Edit on GitHub (Easiest)

No setup required! Just edit files directly on GitHub:

1. Go to the file you want to edit on GitHub
2. Click the pencil icon (✏️) to edit
3. Make your changes
4. Commit the changes
5. Create a pull request

**Best for:** Quick edits, small changes, non-technical users

#### Option 2: Edit Locally (More Control)

Edit files on your computer with a code editor:

1. Clone the repository
2. Install a code editor
3. Make changes locally
4. Test changes
5. Push to GitHub

**Best for:** Larger edits, multiple files, previewing changes

### Editing on GitHub

#### Step 1: Find the File

1. Go to `https://github.com/jpmcWorkers/workers.github.io`
2. Navigate to the file you want to edit
   - Newsletters: `src/pages/newsletters/`
   - Resources: `src/pages/content/`

#### Step 2: Edit the File

1. Click the pencil icon (✏️) in the top right
2. Make your changes in the editor
3. Scroll down to "Commit changes"
4. Write a brief description of your changes
5. Click "Commit changes"

#### Step 3: Create a Pull Request

1. After committing, you'll see a banner suggesting a pull request
2. Click "Compare & pull request"
3. Fill in the description
4. Click "Create pull request"

Your changes will be reviewed and merged!

### Editing Locally

#### Step 1: Install Prerequisites

You'll need:
- **Git** - [Download here](https://git-scm.com/)
- **A code editor** - We recommend [VS Code](https://code.visualstudio.com/) (free)

#### Step 2: Clone the Repository

1. Open a terminal (Command Prompt on Windows, Terminal on Mac)
2. Navigate to where you want the project:
```bash
cd ~/Documents  # or wherever you want it
```

3. Clone the repository:
```bash
git clone https://github.com/jpmcWorkers/workers.github.io.git
cd workers.github.io
```

#### Step 3: Install VS Code (Recommended)

1. Download VS Code from [code.visualstudio.com](https://code.visualstudio.com/)
2. Install it
3. Open the project folder in VS Code:
   - File → Open Folder
   - Select the `workers.github.io` folder

#### Step 4: Install Markdown Extension

VS Code has built-in Markdown support, but you can enhance it:

1. Open VS Code
2. Click the Extensions icon (or press `Ctrl+Shift+X`)
3. Search for "Markdown All in One"
4. Click Install

### File Organization

Content files are organized like this:

```
src/pages/
├── newsletters/          # Newsletter files
│   ├── 2025-05.md
│   ├── 2025-06.md
│   └── ...
└── content/              # Resource pages
    ├── qa.md
    ├── mission.md
    └── ...
```

---

## Creating Newsletters

Newsletters are monthly updates published on the website. They appear on the `/newsletters` page, are sorted by date (newest first), and can be marked as "featured".

### Quick Steps

1. Create new file: `src/pages/newsletters/YYYY-MM.md`
2. Add frontmatter
3. Write content in Markdown
4. Commit and push
5. Verify on site

### Step 1: Create the Newsletter File

**File Naming:** Newsletter files are named by date: `YYYY-MM.md`

Examples:
- `2025-05.md` - May 2025 newsletter
- `2025-06.md` - June 2025 newsletter
- `mayday2025.md` - Special newsletter (can use custom names)

**Location:** `src/pages/newsletters/`

**On GitHub:**
1. Go to `src/pages/newsletters/`
2. Click "Add file" → "Create new file"
3. Name it `2025-12.md` (or your date)

**Locally:**
1. Create a new file: `src/pages/newsletters/2025-12.md`
2. Open it in your editor

### Step 2: Add Frontmatter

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

#### Frontmatter Fields Explained

- **title** (required) - Full title of the newsletter
- **date** (required) - Publication date (YYYY-MM-DD format)
- **version** (optional) - Version number, usually "1.0"
- **author** (optional) - Author name(s)
- **description** (optional) - Meta description for SEO
- **excerpt** (optional) - Short summary shown on listing page
- **featured** (optional) - Set to `true` to feature on homepage
- **layout** (required) - Always use `~/layouts/Markdown.astro`

#### Example Frontmatter

```markdown
---
title: "December 2025 Newsletter - Year in Review"
date: 2025-12-01
version: "1.0"
author: "JWA Team"
description: "A look back at 2025 and what we accomplished together"
excerpt: "2025 was a year of growth and progress for the JPMC Workers Alliance. Here's what we achieved together."
featured: true
layout: ~/layouts/Markdown.astro
---
```

### Step 3: Write the Content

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

## What's Next?

Looking ahead to 2026, we're planning:

1. More in-person events
2. Expanded organizing efforts
3. New resource materials
4. Continued growth

**Thank you** for being part of this movement!

-- The JWA Team
```

### Step 4: Newsletter Structure

While there's no required structure, here's a common pattern:

#### Opening

```markdown
# Happy [Month]!

Welcome message or introduction from the editor.
```

#### Sections

Use headings to organize content:

```markdown
## Section Title

Content for this section.

### Subsection

More detailed content.
```

#### Closing

```markdown
**What's next?**

Call to action or upcoming events.

-- [Author Name]
```

### Step 5: Common Patterns

#### Monthly Greeting

```markdown
# Happy [Month]!

To the members, supporters, and hangers-on of the JPMC Workers Alliance...
```

#### Event Announcements

```markdown
## Upcoming Events

**Pizza Party - December 15th**
Join us for pizza and organizing in the 2J wing at 5 PM.
```

#### Member Stories

```markdown
## Member Spotlight

*This section features stories from our members.*

I worked at JPMC for five years and experienced...
```

#### Call to Action

```markdown
**What's next?**

If you'd like to get involved, [join us](/join-us) or email us at...
```

### Step 6: Best Practices

#### 1. Write Clear, Engaging Headlines

```markdown
# ✅ Good: "December 2025 Newsletter - Year in Review"
# ❌ Bad: "Newsletter"
```

#### 2. Use Excerpts Effectively

The excerpt appears on the listing page - make it compelling:

```markdown
excerpt: "2025 was a year of growth. Here's what we accomplished together."
```

#### 3. Break Up Long Text

Use headings, lists, and paragraphs to make content scannable:

```markdown
## Section 1
Content here.

## Section 2
More content.
```

#### 4. Include Calls to Action

Always end with a way for readers to get involved:

```markdown
**Want to help?** [Join us](/join-us) or email jpmcWorkers@gmail.com
```

### Step 7: Save and Commit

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

### Step 8: Verify

After your newsletter is merged:

1. Wait a few minutes for the site to rebuild
2. Visit `https://jpmcworkers.com/newsletters`
3. Your newsletter should appear at the top (newest first)
4. Click on it to view the full content

### Troubleshooting Newsletters

**Newsletter doesn't appear:**
- Check the date format: `YYYY-MM-DD`
- Verify the file is in `src/pages/newsletters/`
- Make sure frontmatter is correct (between `---` lines)
- Wait a few minutes for the site to rebuild

**Date sorting is wrong:**
- Ensure date is in `YYYY-MM-DD` format
- Check for typos in the date field
- Verify the file name matches the date (optional but recommended)

**Formatting looks wrong:**
- Check Markdown syntax
- Make sure headings use `#` correctly
- Verify lists use `-` or numbers correctly
- Check that links are formatted properly

---

## Creating Resources

Resources are informational pages that help visitors understand union organizing, workplace rights, common questions, how to get involved, and issues and topics.

Examples of resources:
- Q&A pages
- Mission statements
- Issue explanations
- How-to guides
- Contact information

### Quick Steps

1. Create new file in `src/pages/content/`
2. Add frontmatter
3. Write content in Markdown
4. Commit and push
5. Verify on site

### Step 1: Create the Resource File

**File Naming:** Resource files use descriptive names in `kebab-case`:

Examples:
- `qa.md` - Questions and Answers
- `mission.md` - Mission statement
- `carpool.md` - Carpool information
- `rto-petition-status.md` - RTO petition status

**Location:** `src/pages/content/`

**On GitHub:**
1. Go to `src/pages/content/`
2. Click "Add file" → "Create new file"
3. Name it `my-resource.md`

**Locally:**
1. Create: `src/pages/content/my-resource.md`
2. Open in your editor

### Step 2: Add Frontmatter

Resources use this frontmatter template:

```markdown
---
title: "Resource Title"
description: "Brief description of the resource"
order: 1
tags: ["tag1", "tag2", "tag3"]
layout: ~/layouts/Markdown.astro
---
```

#### Frontmatter Fields Explained

- **title** (required) - Page title
- **description** (optional) - Brief description for SEO and listings
- **order** (optional) - Number for sorting (lower numbers appear first)
- **tags** (optional) - Array of tags for categorization
- **layout** (required) - Always use `~/layouts/Markdown.astro`

#### Example Frontmatter

```markdown
---
title: "Workplace Rights FAQ"
description: "Common questions about your rights as a worker"
order: 5
tags: ["rights", "faq", "legal", "education"]
layout: ~/layouts/Markdown.astro
---
```

### Step 3: Write the Content

After frontmatter, write your content in Markdown:

```markdown
---
title: "Workplace Rights FAQ"
description: "Common questions about your rights as a worker"
order: 5
tags: ["rights", "faq", "legal"]
layout: ~/layouts/Markdown.astro
---

# Workplace Rights FAQ

## What are my rights as a worker?

You have the right to:

- Organize with coworkers
- Discuss working conditions
- File complaints about safety
- And more...

## Can I be fired for organizing?

[Answer here]

## How do I file a complaint?

[Answer here]
```

### Step 4: Understanding Tags

Tags help organize and categorize resources. Common tags include:

- `education` - Educational content
- `union-structure` - Information about unions
- `rights` - Worker rights information
- `legal` - Legal information
- `organizing` - Organizing guides
- `faq` - Frequently asked questions
- `workplace-issues` - Issues in the workplace

#### Using Tags

```markdown
tags: ["education", "union-structure", "rights"]
```

Tags are used for:
- Filtering resources
- Related content suggestions
- Organization and discovery

### Step 5: Understanding Order

The `order` field controls how resources appear in listings:

```markdown
order: 1  # Appears first
order: 5  # Appears later
order: 10 # Appears even later
```

**Tips:**
- Use increments of 5 or 10 (easier to insert items later)
- Lower numbers appear first
- If no order is specified, resources are sorted alphabetically

### Step 6: Resource Structure

While structure varies, here are common patterns:

#### FAQ Format

```markdown
# Questions and Answers

## Question 1?

Answer here.

## Question 2?

Answer here.
```

#### Guide Format

```markdown
# Guide Title

## Introduction

Overview of the topic.

## Step 1: First Step

Instructions here.

## Step 2: Second Step

More instructions.
```

#### Information Page

```markdown
# Topic Title

## Overview

Introduction to the topic.

## Key Points

- Point 1
- Point 2
- Point 3

## Resources

Links to additional resources.
```

### Step 7: Linking Resources

Resources automatically appear in the resources section. To link to them:

```markdown
[Link text](/content/resource-name)
```

For example:
```markdown
See our [Q&A page](/content/qa) for more information.
```

### Step 8: Save and Commit

**On GitHub:**
1. Scroll to bottom
2. Commit message: "Add [resource name] resource"
3. Click "Commit new file"

**Locally:**
```bash
git add src/pages/content/my-resource.md
git commit -m "Add my-resource resource"
git push
```

### Step 9: Verify

After your resource is merged:

1. Wait for site rebuild
2. Visit `https://jpmcworkers.com/content`
3. Your resource should appear in the list
4. Click to view the full page

### Updating Existing Resources

To update an existing resource:

1. Find the resource file in `src/pages/content/`
2. Edit the file (on GitHub or locally)
3. Update frontmatter or content as needed
4. Save and commit

**Common updates:**
- Update title in frontmatter
- Change description
- Add/remove tags
- Change order number
- Update content

### Best Practices for Resources

#### 1. Write Clear Titles

```markdown
# ✅ Good: "Workplace Rights FAQ"
# ❌ Bad: "Rights"
```

#### 2. Use Descriptive Descriptions

```markdown
description: "Common questions about your rights as a worker and how to exercise them"
```

#### 3. Organize with Headings

Use clear heading hierarchy:
```markdown
# Main Title
## Section
### Subsection
```

#### 4. Use Tags Consistently

Stick to existing tags when possible, or use clear, descriptive new tags.

#### 5. Keep Content Focused

Each resource should cover one topic thoroughly.

### Troubleshooting Resources

**Resource doesn't appear:**
- Check file is in `src/pages/content/`
- Verify frontmatter is correct
- Ensure layout field is set
- Wait for site rebuild

**Wrong order:**
- Check the `order` field
- Lower numbers appear first
- Resources without order are alphabetical

**Tags not working:**
- Tags should be in array format: `["tag1", "tag2"]`
- Use quotes around each tag
- Separate with commas

---

## Adding Images

### Quick Steps

1. Add image file to `public/images/`
2. Optionally add preview image
3. Images appear automatically in media library
4. Use in content with `/images/filename.png`

### Step 1: Prepare Your Image

**Supported formats:**
- PNG (recommended for graphics)
- JPG/JPEG (for photos)
- WebP (modern format)
- GIF (for animations)

**Best practices:**
- Optimize images before uploading
- Use appropriate format (PNG for graphics, JPG for photos)
- Keep file sizes reasonable (< 1MB when possible)

### Step 2: Add Image File

**On GitHub:**
1. Go to `public/images/`
2. Click "Add file" → "Upload files"
3. Drag and drop or select image
4. Commit

**Locally:**
1. Copy image to `public/images/`
2. Commit:
```bash
git add public/images/my-image.png
git commit -m "Add image: my-image.png"
git push
```

### Step 3: Organize (Optional)

You can organize images in folders:

```
public/images/
  ├── posters/
  │   ├── poster-1.png
  │   └── poster-2.png
  └── logos/
      └── logo.png
```

### Step 4: Use in Content

Reference images in Markdown:

```markdown
![Alt text](/images/filename.png)
```

Or in folders:

```markdown
![Alt text](/images/posters/poster-1.png)
```

### Image Naming

**Best practices:**
- Use descriptive names: `pizza-party-poster.png`
- Use lowercase with hyphens
- Include purpose: `newsletter-header-dec-2025.png`

### Adding Preview Images

For folders, you can add a preview:

1. Create folder: `public/images/my-folder/`
2. Add main image: `public/images/my-folder/main.png`
3. Add preview: `public/images/my-folder/preview.png`

The preview will be used in the media library listing.

### Using Images

#### In Markdown

```markdown
![Poster for pizza party](/images/posters/pizza-party.png)
```

#### With Links

```markdown
[![Poster](/images/posters/pizza-party.png)](https://example.com)
```

#### In HTML (Astro files)

```html
<img src="/images/poster.png" alt="Poster description" />
```

### Image Guidelines

#### File Sizes

- Small images: < 100KB
- Medium images: < 500KB
- Large images: < 1MB (when possible)

#### Dimensions

- Posters: 1500x750px or similar
- Logos: 200x200px or similar
- Photos: Optimize to reasonable size

#### Alt Text

Always include descriptive alt text:

```markdown
![Description of what's in the image](/images/path.png)
```

### Troubleshooting Images

**Image not showing:**
- Check path is correct: `/images/filename.png`
- Verify file exists in `public/images/`
- Check file extension matches
- Wait for site rebuild

**Image too large:**
- Optimize image before uploading
- Use image compression tools
- Consider using WebP format

**Wrong format:**
- Convert to supported format (PNG, JPG, WebP, GIF)
- Use appropriate format for content type

---

## Creating Booklets

### Quick Steps

1. Add PDF/image file to `public/booklets/`
2. Optionally add preview image
3. Booklet appears automatically in collection
4. Accessible at `/booklet` page

### Step 1: Prepare Booklet File

**Supported formats:**
- PDF (recommended)
- PNG, JPG (for image-based booklets)

**Best practices:**
- Optimize PDF file size
- Use clear, readable format
- Include proper metadata in PDF

### Step 2: Add Booklet File

**On GitHub:**
1. Go to `public/booklets/`
2. Click "Add file" → "Upload files"
3. Upload your booklet file
4. Commit

**Locally:**
1. Copy booklet to `public/booklets/`
2. Commit:
```bash
git add public/booklets/my-booklet.pdf
git commit -m "Add booklet: my-booklet"
git push
```

### Step 3: Organize in Folders (Recommended)

Create a folder for each booklet:

```
public/booklets/
  ├── right-to-union/
  │   ├── Right-to-Union.pdf
  │   └── preview.png (optional)
  └── organizing-guide/
      ├── organizing-guide.pdf
      └── preview.png (optional)
```

### Step 4: Add Preview (Optional)

For better display in the library:

1. Create preview image (thumbnail)
2. Name it `preview.png` (or `preview.jpg`)
3. Place in same folder as booklet

Example:
```
public/booklets/my-booklet/
  ├── my-booklet.pdf
  └── preview.png
```

### Booklet Naming

**Best practices:**
- Use descriptive folder names: `right-to-union`
- Use clear file names: `Right-to-Union.pdf`
- Keep names consistent

### Booklet Structure

Booklets are organized in folders:

```
public/booklets/
  ├── booklet-name/
  │   ├── main-file.pdf (or .png)
  │   └── preview.png (optional)
```

The system automatically:
- Detects the main file
- Uses preview if available
- Displays in the booklet collection

### Using Booklets

Booklets appear automatically on:
- `/booklet` page
- Media library (if configured)

Link to booklets:

```markdown
[Download booklet](/booklets/booklet-name/main-file.pdf)
```

### Best Practices for Booklets

#### File Organization

- One folder per booklet
- Clear, descriptive folder names
- Consistent naming convention

#### Preview Images

- Create thumbnails for better UX
- Use PNG or JPG format
- Keep previews small (< 200KB)

#### PDF Quality

- Ensure PDFs are readable
- Optimize file size
- Include proper metadata

### Troubleshooting Booklets

**Booklet not appearing:**
- Check file is in `public/booklets/`
- Verify file format is supported
- Wait for site rebuild
- Check folder structure is correct

**Preview not showing:**
- Verify preview file is named `preview.png` or `preview.jpg`
- Check preview is in same folder as main file
- Ensure preview format is supported

**File too large:**
- Optimize PDF file size
- Compress images if using image format
- Consider splitting into multiple booklets

---

## Formatting Content

Markdown is a simple way to format text using plain text characters. It's easy to read and write.

### Text Formatting

#### Bold and Italic

```markdown
**bold text** or __bold text__
*italic text* or _italic text_
***bold and italic*** or ___bold and italic___
```

**Result:**
- **bold text**
- *italic text*
- ***bold and italic***

#### Strikethrough

```markdown
~~strikethrough text~~
```

**Result:** ~~strikethrough text~~

#### Inline Code

```markdown
Use `code` for technical terms or file names.
```

**Result:** Use `code` for technical terms.

### Headings

Headings create document structure:

```markdown
# Heading 1 (largest)
## Heading 2
### Heading 3
#### Heading 4
##### Heading 5
###### Heading 6 (smallest)
```

**Best Practice:** Use only one H1 per page (the main title).

### Lists

#### Unordered Lists (Bullets)

```markdown
- Item 1
- Item 2
- Item 3

Or using asterisks:
* Item 1
* Item 2
* Item 3
```

**Result:**
- Item 1
- Item 2
- Item 3

#### Ordered Lists (Numbers)

```markdown
1. First item
2. Second item
3. Third item
```

**Result:**
1. First item
2. Second item
3. Third item

#### Nested Lists

```markdown
- Main item
  - Sub-item 1
  - Sub-item 2
- Another main item
  1. Numbered sub-item
  2. Another numbered sub-item
```

### Links

#### Basic Links

```markdown
[Link text](https://example.com)
```

**Result:** [Link text](https://example.com)

#### Links with Titles

```markdown
[Link text](https://example.com "Hover text")
```

#### Internal Links

```markdown
[About Us](/mission)
[Newsletters](/newsletters)
[Q&A](/content/qa)
```

#### Reference-Style Links

```markdown
[Link text][reference]

[reference]: https://example.com
```

### Images

#### Basic Images

```markdown
![Alt text](/images/poster.png)
```

#### Images with Links

```markdown
[![Alt text](/images/poster.png)](https://example.com)
```

#### Image Best Practices

- Always include descriptive alt text
- Use relative paths: `/images/filename.png`
- Optimize images before uploading
- Use appropriate file formats (PNG for graphics, JPG for photos)

### Code Blocks

#### Inline Code

```markdown
Use `npm install` to install packages.
```

#### Code Blocks

Use triple backticks with optional language:

````markdown
```javascript
function hello() {
  console.log("Hello, world!");
}
```
````

**Result:**
```javascript
function hello() {
  console.log("Hello, world!");
}
```

### Blockquotes

```markdown
> This is a blockquote.
> It can span multiple lines.
>
> You can have paragraphs within blockquotes.
```

**Result:**
> This is a blockquote.
> It can span multiple lines.
>
> You can have paragraphs within blockquotes.

### Horizontal Rules

```markdown
---

Or

***

Or

___
```

**Result:** Creates a horizontal line

### Tables

```markdown
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Row 1    | Data     | Data     |
| Row 2    | Data     | Data     |
```

**Result:**

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Row 1    | Data     | Data     |
| Row 2    | Data     | Data     |

### Common Patterns

#### Callout Boxes

While not standard Markdown, you can use blockquotes:

```markdown
> **Important:** This is important information!
>
> Make sure to read this carefully.
```

#### Task Lists

```markdown
- [x] Completed task
- [ ] Incomplete task
- [ ] Another task
```

**Result:**
- [x] Completed task
- [ ] Incomplete task
- [ ] Another task

### Best Practices for Formatting

#### 1. Use Consistent Heading Levels

```markdown
# Main Title (H1 - only one)
## Section (H2)
### Subsection (H3)
```

#### 2. Keep Lists Consistent

Use the same bullet style throughout:
```markdown
- Item 1
- Item 2
- Item 3
```

#### 3. Write Descriptive Link Text

```markdown
# ✅ Good
[Read our mission statement](/mission)

# ❌ Bad
[Click here](/mission)
```

#### 4. Use Emphasis Sparingly

Too much bold/italic is hard to read:
```markdown
# ✅ Good
This is **important** information.

# ❌ Bad
This is **very** **important** **information** that you **must** read.
```

#### 5. Break Up Long Paragraphs

Use headings, lists, and line breaks to make content scannable.

### Troubleshooting Formatting

**Formatting not working:**
- Check for typos in Markdown syntax
- Ensure proper spacing (blank lines between elements)
- Verify special characters are escaped if needed

**Lists not formatting:**
- Make sure there's a blank line before lists
- Check indentation for nested lists (2 spaces)
- Verify list markers (`-`, `*`, or numbers)

**Links broken:**
- Check URL format: `[text](url)`
- Verify internal paths start with `/`
- Test external URLs in a browser

**Images not showing:**
- Verify image path is correct
- Check file exists in `public/images/`
- Ensure alt text is included

---

## Related Documentation

- [Content Workflow](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Guide#content-explanation-content-workflow)
- [File Naming Conventions](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--file-naming)
- [Markdown Syntax Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--markdown-syntax)
- [Frontmatter Schemas Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--frontmatter-schemas)
- [Content Types Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--content-types)
- [Image Guidelines Reference](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/Content-Reference#content--image-guidelines)

