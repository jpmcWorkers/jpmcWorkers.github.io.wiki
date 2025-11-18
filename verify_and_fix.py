#!/usr/bin/env python3
"""
Comprehensive verification and fixing of wiki documentation.
"""

import os
import re
from pathlib import Path

# Get all markdown files
md_files = [f.replace('.md', '') for f in os.listdir('.') if f.endswith('.md')]

# Link replacements - non-existent files to anchor links
LINK_FIXES = [
    # Development Reference sections
    (r'Development-Reference-Project-Structure', 'Development-Reference#development--project-structure'),
    (r'Development-Reference-Component-API', 'Development-Reference#development--component-api'),
    (r'Development-Reference-Content-Schemas', 'Development-Reference#development--content-schemas'),
    (r'Development-Reference-Styling-System', 'Development-Reference#development--styling-system'),
    (r'Development-Reference-Build-Commands', 'Development-Reference#development--build-commands'),
    (r'Development-Reference-Deployment-Config', 'Development-Reference#development--deployment-config'),
    (r'Development-Reference-Navigation-Config', 'Development-Reference#development--navigation-config'),
    
    # Development Guide sections
    (r'Development-Explanation-Why-Astro', 'Development-Guide#development-explanation-why-astro'),
    (r'Development-Explanation-Content-Collections', 'Development-Guide#development-explanation-content-collections'),
    (r'Development-Explanation-Component-Patterns', 'Development-Guide#development-explanation-component-patterns'),
    (r'Development-Explanation-Architecture-Overview', 'Development-Guide#development-explanation-architecture-overview'),
    (r'Development-Explanation-Deployment-Workflow', 'Development-Guide#development-explanation-deployment-workflow'),
    (r'Development-Explanation-Styling-Approach', 'Development-Guide#development-explanation-styling-approach'),
    
    # Content Guide sections
    (r'Content-Explanation-Content-Organization', 'Content-Guide#content-explanation-content-organization'),
]

def fix_links_in_file(filepath):
    """Fix broken links in a file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes = []
    
    # Fix links
    for old_pattern, new_link in LINK_FIXES:
        # Replace in full URLs
        pattern = rf'https://github\.com/jpmcWorkers/jpmcWorkers\.github\.io/wiki/{re.escape(old_pattern)}'
        replacement = f'https://github.com/jpmcWorkers/jpmcWorkers.github.io/wiki/{new_link}'
        
        new_content = re.sub(pattern, replacement, content, flags=re.IGNORECASE)
        if new_content != content:
            changes.append(f"Fixed: {old_pattern} → {new_link}")
            content = new_content
    
    # Write back if changed
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return changes
    
    return []

def verify_sidebar():
    """Verify sidebar links point to existing files."""
    with open('_Sidebar.md', 'r', encoding='utf-8') as f:
        sidebar = f.read()
    
    # Extract all links from sidebar
    links = re.findall(r'\[.*?\]\(([^)]+)\)', sidebar)
    broken = []
    
    for link in links:
        if link.startswith('http'):
            continue
        if link not in md_files:
            broken.append(link)
    
    return broken

def main():
    """Main function."""
    print("Verifying and fixing wiki documentation...\n")
    
    # Fix sidebar Home reference
    if 'Home' not in md_files and 'JPMC-Workers-Alliance-Website' in md_files:
        with open('_Sidebar.md', 'r', encoding='utf-8') as f:
            sidebar = f.read()
        
        if 'Home' in sidebar:
            sidebar = sidebar.replace('[Home](Home)', '[Home](JPMC-Workers-Alliance-Website)')
            with open('_Sidebar.md', 'w', encoding='utf-8') as f:
                f.write(sidebar)
            print("Fixed sidebar: Home → JPMC-Workers-Alliance-Website\n")
    
    # Verify sidebar
    broken_sidebar = verify_sidebar()
    if broken_sidebar:
        print(f"Warning: Broken sidebar links: {broken_sidebar}\n")
    else:
        print("✓ All sidebar links are valid\n")
    
    # Fix links in all files
    md_file_paths = [f for f in os.listdir('.') if f.endswith('.md')]
    total_changes = 0
    files_changed = 0
    
    for filename in sorted(md_file_paths):
        changes = fix_links_in_file(filename)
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

