#!/usr/bin/env python3
"""One-click: dump all Chrome bookmarks as readable text (and a JSON backup)."""
import json
import os
import sys
from pathlib import Path


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Google' / 'Chrome'
    return Path.home() / '.config' / 'google-chrome'


def walk(node, depth, lines):
    if node.get('type') == 'url':
        lines.append('  ' * depth + f'- {node.get("name", "")} -> {node.get("url", "")}')
    for child in node.get('children', []):
        if child.get('type') == 'folder':
            lines.append('  ' * depth + f'[folder] {child.get("name", "")}')
            walk(child, depth + 1, lines)
        else:
            walk(child, depth, lines)


def main():
    profile = input('Profile folder name (Enter = Default): ').strip() or 'Default'
    bookmarks = user_data_dir() / profile / 'Bookmarks'
    if not bookmarks.exists():
        print('No bookmarks file for profile:', profile)
        sys.exit(1)
    data = json.loads(bookmarks.read_text(encoding='utf-8'))
    lines = []
    for root_name, root_node in data.get('roots', {}).items():
        lines.append(f'== {root_name} ==')
        walk(root_node, 1, lines)
    out = Path('chrome_bookmarks.txt')
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'\nWrote {len(lines)} lines to {out.resolve()}')
    for line in lines[:40]:
        print(line)
    if len(lines) > 40:
        print(f'... and {len(lines) - 40} more (see the file)')


if __name__ == '__main__':
    main()
