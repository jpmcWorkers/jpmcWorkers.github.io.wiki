#!/usr/bin/env python3
"""
Split consolidated wiki files back into individual files and update sidebar.
"""

import os
import re
from pathlib import Path

# Define the splits based on the consolidated files
SPLITS = {
    'Content-Create.md': [
        {
            'filename': 'Content-01-Setup.md',
            'start': '## Setup',
            'end': '---\n\n## Creating Newsletters',
            'title': '# Content Editor Setup'
        },
        {
            'filename': 'Content-02-Adding-Newsletter.md',
            'start': '## Creating Newsletters',
            'end': '---\n\n## Creating Resources',
            'title': '# Adding a Newsletter'
        },
        {
            'filename': 'Content-03-Adding-Resources.md',
            'start': '## Creating Resources',
            'end': '---\n\n## Adding Images',
            'title': '# Adding Resources'
        },
        {
            'filename': 'Content-How-to-Add-Images.md',
            'start': '## Adding Images',
            'end': '---\n\n## Creating Booklets',
            'title': '# How to Add Images to Library'
        },
        {
            'filename': 'Content-How-to-Create-Booklet-Entry.md',
            'start': '## Creating Booklets',
            'end': '---\n\n## Formatting Content',
            'title': '# How to Create Booklet Entry'
        },
        {
            'filename': 'Content-04-Formatting-Content.md',
            'start': '## Formatting Content',
            'end': '---\n\n## Related Documentation',
            'title': '# Formatting Content'
        },
        {
            'filename': 'Content-How-to-Update-Resource-Page.md',
            'start': '### Updating Existing Resources',
            'end': '### Best Practices for Resources',
            'title': '# How to Update Resource Page'
        }
    ],
    'Development-How-to.md': [
        {
            'filename': 'Development-How-to-Add-API-Endpoint.md',
            'start': '## How to Add an API Endpoint',
            'end': '---\n\n## How to Add a Content Collection',
            'title': '# How to Add an API Endpoint'
        },
        {
            'filename': 'Development-How-to-Add-Content-Collection.md',
            'start': '## How to Add a Content Collection',
            'end': '---\n\n## How to Add a New Page',
            'title': '# How to Add a Content Collection'
        },
        {
            'filename': 'Development-How-to-Add-New-Page.md',
            'start': '## How to Add a New Page',
            'end': '---\n\n## How to Create a Component',
            'title': '# How to Add a New Page'
        },
        {
            'filename': 'Development-How-to-Create-Component.md',
            'start': '## How to Create a Component',
            'end': '---\n\n## How to Deploy Changes',
            'title': '# How to Create a Component'
        },
        {
            'filename': 'Development-How-to-Deploy-Changes.md',
            'start': '## How to Deploy Changes',
            'end': '---\n\n## How to Fix Broken Links',
            'title': '# How to Deploy Changes'
        },
        {
            'filename': 'Development-How-to-Fix-Broken-Links.md',
            'start': '## How to Fix Broken Links',
            'end': '---\n\n## How to Modify Navigation',
            'title': '# How to Fix Broken Links'
        },
        {
            'filename': 'Development-How-to-Modify-Navigation.md',
            'start': '## How to Modify Navigation',
            'end': None,  # Last section
            'title': '# How to Modify Navigation'
        }
    ],
    'Testing-How-to.md': [
        {
            'filename': 'Testing-How-to-Debug-Test-Failures.md',
            'start': '## How to Debug Test Failures',
            'end': '---\n\n## How to Run Tests',
            'title': '# How to Debug Test Failures'
        },
        {
            'filename': 'Testing-How-to-Run-Tests.md',
            'start': '## How to Run Tests',
            'end': '---\n\n## How to Test Accessibility',
            'title': '# How to Run Tests'
        },
        {
            'filename': 'Testing-How-to-Test-Accessibility.md',
            'start': '## How to Test Accessibility',
            'end': '---\n\n## How to Write a Test',
            'title': '# How to Test Accessibility'
        },
        {
            'filename': 'Testing-How-to-Write-Test.md',
            'start': '## How to Write a Test',
            'end': None,  # Last section
            'title': '# How to Write a Test'
        }
    ],
    'Content-Reference.md': [
        {
            'filename': 'Content-Reference-Markdown-Syntax.md',
            'start': '## Markdown Syntax Reference',
            'end': '---',
            'title': '# Markdown Syntax Reference'
        },
        {
            'filename': 'Content-Reference-File-Naming-Conventions.md',
            'start': '## File Naming Conventions Reference',
            'end': '---',
            'title': '# File Naming Conventions Reference'
        }
    ],
    'Testing-Reference.md': [
        {
            'filename': 'Testing-Reference-Playwright-API.md',
            'start': '## Playwright API Reference',
            'end': None,  # Last section
            'title': '# Playwright API Reference'
        }
    ]
}

def extract_section(content, start_marker, end_marker):
    """Extract a section from content between start and end markers."""
    start_idx = content.find(start_marker)
    if start_idx == -1:
        return None
    
    if end_marker:
        end_idx = content.find(end_marker, start_idx)
        if end_idx == -1:
            # Try to find end at next major section
            end_idx = content.find('\n## ', start_idx + len(start_marker))
            if end_idx == -1:
                end_idx = len(content)
        section = content[start_idx:end_idx].strip()
    else:
        section = content[start_idx:].strip()
    
    return section

def split_file(source_file, splits):
    """Split a consolidated file into individual files."""
    if not os.path.exists(source_file):
        print(f"Warning: {source_file} not found, skipping")
        return []
    
    with open(source_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    created_files = []
    
    for split in splits:
        section = extract_section(content, split['start'], split['end'])
        if section:
            # Replace the first heading with the new title
            lines = section.split('\n')
            if lines[0].startswith('##'):
                lines[0] = split['title']
            else:
                lines.insert(0, split['title'])
                lines.insert(1, '')
            
            new_content = '\n'.join(lines)
            
            # Write the new file
            with open(split['filename'], 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            created_files.append(split['filename'])
            print(f"Created: {split['filename']}")
        else:
            print(f"Warning: Could not extract section for {split['filename']}")
    
    return created_files

def update_sidebar():
    """Update the sidebar with all individual files."""
    sidebar_content = """# Training Documentation

## Getting Started
- [Home](Home)
- [Content: Setup](Content-01-Setup)
- [Development: Getting Started](Development-01-Getting-Started)

---

## Content

### Tutorials
- [01 - Setup](Content-01-Setup)
- [02 - Adding Newsletter](Content-02-Adding-Newsletter)
- [03 - Adding Resources](Content-03-Adding-Resources)
- [04 - Formatting Content](Content-04-Formatting-Content)

### How-to Guides
- [Add Images](Content-How-to-Add-Images)
- [Add Newsletter](Content-How-to-Add-Newsletter)
- [Create Booklet Entry](Content-How-to-Create-Booklet-Entry)
- [Update Resource Page](Content-How-to-Update-Resource-Page)
- [Update Navigation Description](Content-How-to-Update-Navigation-Description)

### Reference
- [Content Reference](Content-Reference)
- [Markdown Syntax](Content-Reference-Markdown-Syntax)
- [File Naming Conventions](Content-Reference-File-Naming-Conventions)

### Guides
- [Content Guide](Content-Guide)

---

## Development

### Tutorials
- [01 - Getting Started](Development-01-Getting-Started)
- [02 - Understanding Astro](Development-02-Understanding-Astro)
- [03 - Your First Component](Development-03-Your-First-Component)
- [04 - Content Collections](Development-04-Content-Collections)
- [05 - Styling with Tailwind](Development-05-Styling-with-Tailwind)

### How-to Guides
- [Add API Endpoint](Development-How-to-Add-API-Endpoint)
- [Add Content Collection](Development-How-to-Add-Content-Collection)
- [Add New Page](Development-How-to-Add-New-Page)
- [Create Component](Development-How-to-Create-Component)
- [Deploy Changes](Development-How-to-Deploy-Changes)
- [Fix Broken Links](Development-How-to-Fix-Broken-Links)
- [Modify Navigation](Development-How-to-Modify-Navigation)

### Reference
- [Development Reference](Development-Reference)

### Guides
- [Development Guide](Development-Guide)

---

## Testing

### Tutorial
- [Testing Basics](Testing-01-Basics)

### How-to Guides
- [Debug Test Failures](Testing-How-to-Debug-Test-Failures)
- [Run Tests](Testing-How-to-Run-Tests)
- [Test Accessibility](Testing-How-to-Test-Accessibility)
- [Write a Test](Testing-How-to-Write-Test)

### Reference
- [Testing Reference](Testing-Reference)
- [Playwright API Reference](Testing-Reference-Playwright-API)

### Guides
- [Testing Guide](Testing-Guide)

---

## Official Documentation
- [Astro Docs](https://docs.astro.build)
- [Tailwind CSS Docs](https://tailwindcss.com/docs)
- [Playwright Docs](https://playwright.dev/docs)

"""
    
    with open('_Sidebar.md', 'w', encoding='utf-8') as f:
        f.write(sidebar_content)
    print("Updated: _Sidebar.md")

def main():
    """Main function to split all files."""
    print("Splitting consolidated files...")
    
    all_created = []
    
    for source_file, splits in SPLITS.items():
        print(f"\nProcessing {source_file}...")
        created = split_file(source_file, splits)
        all_created.extend(created)
    
    print("\nUpdating sidebar...")
    update_sidebar()
    
    print(f"\nDone! Created {len(all_created)} files.")
    print("\nNote: You may want to delete the consolidated files after verifying the splits.")

if __name__ == '__main__':
    main()

