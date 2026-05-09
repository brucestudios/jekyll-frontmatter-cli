#!/usr/bin/env python3
"""
Jekyll Frontmatter CLI Tool

A command-line utility for managing frontmatter in Jekyll markdown files.
Supports adding, updating, and deleting frontmatter properties.
"""

import argparse
import sys
import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional, List


def parse_frontmatter(content: str) -> tuple[Optional[Dict[str, Any]], str]:
    """
    Parse frontmatter from markdown content.
    
    Returns:
        tuple: (frontmatter_dict, content_without_frontmatter)
               frontmatter_dict is None if no frontmatter found
    """
    if not content.startswith('---\n'):
        return None, content
    
    # Find the end of frontmatter
    end_index = content.find('\n---\n', 4)
    if end_index == -1:
        return None, content
    
    frontmatter_text = content[4:end_index]
    remaining_content = content[end_index + 5:]  # Skip '\n---\n'
    
    try:
        frontmatter = yaml.safe_load(frontmatter_text)
        if frontmatter is None:
            frontmatter = {}
        return frontmatter, remaining_content
    except yaml.YAMLError:
        return None, content


def format_frontmatter(frontmatter: Dict[str, Any]) -> str:
    """
    Format frontmatter dictionary as YAML string.
    """
    if not frontmatter:
        return ''
    return '---\n' + yaml.dump(frontmatter, default_flow_style=False) + '---\n'


def process_file(file_path: Path, 
                 action: str, 
                 properties: Dict[str, Any],
                 delete_keys: Optional[List[str]] = None) -> bool:
    """
    Process a single markdown file.
    
    Args:
        file_path: Path to the markdown file
        action: 'add', 'update', or 'delete'
        properties: Dictionary of properties to add/update
        delete_keys: List of keys to delete (for delete action)
    
    Returns:
        bool: True if file was modified, False otherwise
    """
    if not file_path.exists():
        print(f"Error: File {file_path} does not exist")
        return False
    
    if file_path.suffix.lower() not in ['.md', '.markdown']:
        print(f"Warning: {file_path} does not appear to be a markdown file")
    
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return False
    
    frontmatter, remaining_content = parse_frontmatter(content)
    
    modified = False
    
    if action == 'add':
        if frontmatter is None:
            # No existing frontmatter, create new one
            frontmatter = properties.copy()
            modified = True
        else:
            # Add only new properties that don't exist
            for key, value in properties.items():
                if key not in frontmatter:
                    frontmatter[key] = value
                    modified = True
    
    elif action == 'update':
        if frontmatter is None:
            # Create frontmatter if it doesn't exist
            frontmatter = properties.copy()
            modified = True
        else:
            # Update existing properties
            for key, value in properties.items():
                if key in frontmatter and frontmatter[key] != value:
                    frontmatter[key] = value
                    modified = True
                elif key not in frontmatter:
                    frontmatter[key] = value
                    modified = True
    
    elif action == 'delete':
        if frontmatter is None:
            # Nothing to delete
            return False
        
        # Delete specified keys
        for key in delete_keys or []:
            if key in frontmatter:
                del frontmatter[key]
                modified = True
    
    if modified:
        new_content = format_frontmatter(frontmatter) + remaining_content
        try:
            file_path.write_text(new_content, encoding='utf-8')
            return True
        except Exception as e:
            print(f"Error writing {file_path}: {e}")
            return False
    
    return False


def main():
    parser = argparse.ArgumentParser(
        description="Manage frontmatter in Jekyll markdown files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Add frontmatter to a file
  jekyll-frontmatter add --title "My Post" --date "2026-05-09" post.md
  
  # Update existing frontmatter
  jekyll-frontmatter update --tags "jekyll,cli" post.md
  
  # Delete specific frontmatter properties
  jekyll-frontmatter delete --tags --category post.md
  
  # Process multiple files
  jekyll-frontmatter add --layout "post" *.md
        """
    )
    
    subparsers = parser.add_subparsers(dest='action', help='Action to perform')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add frontmatter properties')
    add_parser.add_argument('files', nargs='+', help='Markdown files to process')
    # Add common frontmatter properties as arguments
    add_parser.add_argument('--title', help='Post title')
    add_parser.add_argument('--date', help='Post date (YYYY-MM-DD)')
    add_parser.add_argument('--layout', help='Layout to use')
    add_parser.add_argument('--tags', help='Tags (comma-separated or space-separated)')
    add_parser.add_argument('--category', help='Category')
    add_parser.add_argument('--permalink', help='Permalink')
    
    # Update command
    update_parser = subparsers.add_parser('update', help='Update frontmatter properties')
    update_parser.add_argument('files', nargs='+', help='Markdown files to process')
    update_parser.add_argument('--title', help='Post title')
    update_parser.add_argument('--date', help='Post date (YYYY-MM-DD)')
    update_parser.add_argument('--layout', help='Layout to use')
    update_parser.add_argument('--tags', help='Tags (comma-separated or space-separated)')
    update_parser.add_argument('--category', help='Category')
    update_parser.add_argument('--permalink', help='Permalink')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete frontmatter properties')
    delete_parser.add_argument('files', nargs='+', help='Markdown files to process')
    delete_parser.add_argument('--title', action='store_true', help='Delete title')
    delete_parser.add_argument('--date', action='store_true', help='Delete date')
    delete_parser.add_argument('--layout', action='store_true', help='Delete layout')
    delete_parser.add_argument('--tags', action='store_true', help='Delete tags')
    delete_parser.add_argument('--category', action='store_true', help='Delete category')
    delete_parser.add_argument('--permalink', action='store_true', help='Delete permalink')
    
    args = parser.parse_args()
    
    if not args.action:
        parser.print_help()
        return 1
    
    # Prepare properties dictionary
    properties = {}
    if hasattr(args, 'title') and args.title is not None:
        if args.action == 'delete':
            # For delete, we handle separately
            pass
        else:
            properties['title'] = args.title
    
    if hasattr(args, 'date') and args.date is not None:
        if args.action == 'delete':
            pass
        else:
            properties['date'] = args.date
    
    if hasattr(args, 'layout') and args.layout is not None:
        if args.action == 'delete':
            pass
        else:
            properties['layout'] = args.layout
    
    if hasattr(args, 'tags') and args.tags is not None:
        if args.action == 'delete':
            pass
        else:
            # Convert tags to list if it's a string
            if isinstance(args.tags, str):
                # Split by comma or space
                tags = [tag.strip() for tag in args.tags.replace(',', ' ').split()]
                properties['tags'] = tags
            else:
                properties['tags'] = args.tags
    
    if hasattr(args, 'category') and args.category is not None:
        if args.action == 'delete':
            pass
        else:
            properties['category'] = args.category
    
    if hasattr(args, 'permalink') and args.permalink is not None:
        if args.action == 'delete':
            pass
        else:
            properties['permalink'] = args.permalink
    
    # Prepare delete keys for delete action
    delete_keys = []
    if args.action == 'delete':
        if args.title:
            delete_keys.append('title')
        if args.date:
            delete_keys.append('date')
        if args.layout:
            delete_keys.append('layout')
        if args.tags:
            delete_keys.append('tags')
        if args.category:
            delete_keys.append('category')
        if args.permalink:
            delete_keys.append('permalink')
    
    # Process files
    modified_count = 0
    for file_pattern in args.files:
        # Handle glob patterns
        from glob import glob
        files = glob(file_pattern)
        if not files:
            print(f"Warning: No files matched pattern '{file_pattern}'")
            continue
        
        for file_path in files:
            path = Path(file_path)
            if process_file(path, args.action, properties, 
                          delete_keys if args.action == 'delete' else None):
                modified_count += 1
                print(f"Modified: {path}")
            else:
                print(f"No change: {path}")
    
    print(f"\nProcessed {len(args.files)} file patterns, modified {modified_count} files.")
    return 0


if __name__ == '__main__':
    sys.exit(main())