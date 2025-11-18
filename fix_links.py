#!/usr/bin/env python3
"""
Fix broken links and inconsistencies in wiki documentation.
"""

import os
import re
from pathlib import Path

# Link replacements - old format to new format
LINK_REPLACEMENTS = [
    # Old consolidated file references
    (r'Content-Create#creating-newsletters', 'Content-02-Adding-Newsletter'),
    (r'Content-Create#creating-resources', 'Content-03-Adding-Resources'),
    (r'Content-Create#adding-images', 'Content-How-to-Add-Images'),
    (r'Content-Create#formatting-content', 'Content-04-Formatting-Content'),
    (r'Content-Create', 'Content-01-Setup'),  # Default fallback
    
    # Development How-to links
    (r'Development-How-to#development--add-new-page', 'Development-How-to-Add-New-Page'),
    (r'Development-How-to#development--create-component', 'Development-How-to-Create-Component'),
    (r'Development-How-to#development--add-content-collection', 'Development-How-to-Add-Content-Collection'),
    (r'Development-How-to#development--fix-broken-links', 'Development-How-to-Fix-Broken-Links'),
    (r'Development-How-to#development--modify-navigation', 'Development-How-to-Modify-Navigation'),
    (r'Development-How-to#development--deploy-changes', 'Development-How-to-Deploy-Changes'),
    (r'Development-How-to#development--add-api-endpoint', 'Development-How-to-Add-API-Endpoint'),
    
    # Testing How-to links
    (r'Testing-How-to#testing--write-test', 'Testing-How-to-Write-Test'),
    (r'Testing-How-to#testing--run-tests', 'Testing-How-to-Run-Tests'),
    (r'Testing-How-to#testing--debug-failures', 'Testing-How-to-Debug-Test-Failures'),
    (r'Testing-How-to#testing--test-accessibility', 'Testing-How-to-Test-Accessibility'),
    
    # Fix incorrect file name references
    (r'Testing-How-to-Debug-Failures', 'Testing-How-to-Debug-Test-Failures'),
    (r'Content-Reference-Image-Guidelines', 'Content-Reference#content--image-guidelines'),
    (r'Content-Reference-Content-Types', 'Content-Reference#content--content-types'),
    (r'Content-Reference-File-Naming', 'Content-Reference-File-Naming-Conventions'),
    (r'Development-Reference-Project-Structure', 'Development-Reference#development--project-structure'),
    (r'Development-Explanation-Why-Astro', 'Development-Guide#development-explanation-why-astro'),
    (r'Development-Explanation-Content-Collections', 'Development-Guide#development-explanation-content-collections'),
    (r'Development-Explanation-Component-Patterns', 'Development-Guide#development-explanation-component-patterns'),
    (r'Development-Explanation-Architecture-Overview', 'Development-Guide#development-explanation-architecture-overview'),
    (r'Content-Explanation-Content-Organization', 'Content-Guide#content-explanation-content-organization'),
]

# Title fixes
TITLE_FIXES = {
    'Content-Guide.md': '# Content Guide',
    'Development-Guide.md': '# Development Guide',
    'Testing-Guide.md': '# Testing Guide',
    'Content-Reference.md': '# Content Reference',
    'Development-Reference.md': '# Development Reference',
    'Testing-Reference.md': '# Testing Reference',
}

def fix_file(filepath):
    """Fix links and titles in a file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes = []
    
    # Fix title if needed
    filename = os.path.basename(filepath)
    if filename in TITLE_FIXES:
        # Check if title needs fixing
        if content.startswith('# Guide Guide') or content.startswith('# Reference Reference'):
            content = content.replace('# Guide Guide', TITLE_FIXES[filename], 1)
            content = content.replace('# Reference Reference', TITLE_FIXES[filename], 1)
            if content != original_content:
                changes.append(f"Fixed title to '{TITLE_FIXES[filename]}'")
    
    # Fix links
    for old_pattern, new_link in LINK_REPLACEMENTS:
        pattern = re.compile(re.escape(old_pattern), re.IGNORECASE)
        matches = pattern.findall(content)
        if matches:
            # Replace in full URLs
            content = re.sub(
                rf'https://github\.com/jpmcWorkers/jpmcWorkers\.github\.io/wiki/{re.escape(old_pattern)}',
                f'https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/{new_link}',
                content,
                flags=re.IGNORECASE
            )
            # Replace in relative links (markdown format)
            content = re.sub(
                rf'\]\(https://github\.com/jpmcWorkers/jpmcWorkers\.github\.io/wiki/{re.escape(old_pattern)}\)',
                f'](https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/{new_link})',
                content,
                flags=re.IGNORECASE
            )
            if content != original_content:
                changes.append(f"Updated link: {old_pattern} → {new_link}")
                original_content = content
    
    # Write back if changed
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return changes
    
    return []

def main():
    """Main function to fix all files."""
    print("Fixing links and titles in wiki documentation...\n")
    
    # Get all markdown files
    md_files = [f for f in os.listdir('.') if f.endswith('.md') and f != 'split_files.py' and f != 'fix_links.py']
    
    total_changes = 0
    files_changed = 0
    
    for filename in sorted(md_files):
        changes = fix_file(filename)
        if changes:
            files_changed += 1
            total_changes += len(changes)
            print(f"{filename}:")
            for change in changes:
                print(f"  - {change}")
            print()
    
    print(f"\nDone! Fixed {total_changes} issues in {files_changed} files.")

if __name__ == '__main__':
    main()

