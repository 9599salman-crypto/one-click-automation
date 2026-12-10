#!/usr/bin/env python3
"""One-click: find & replace text across many files (asks first)."""
import os
import sys


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    old = input('Text to find: ')
    new = input('Replace with: ')
    exts = input('File extensions (e.g. .txt,.md - Enter = all): ').strip().lower()
    allowed = tuple(e.strip() for e in exts.split(',')) if exts else None
    changed = 0
    plan = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
        for name in names:
            if allowed and not name.lower().endswith(allowed):
                continue
            path = os.path.join(root, name)
            try:
                text = open(path, encoding='utf-8').read()
            except (OSError, UnicodeDecodeError):
                continue
            if old in text:
                plan.append((path, text, text.replace(old, new)))
    if not plan:
        print('No matches found.')
        return
    print(f'{len(plan)} files contain the text. Show + confirm:')
    for path, _a, _b in plan[:10]:
        print('  ', path)
    if input(f'Replace in {len(plan)} files? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for path, _a, new_text in plan:
        open(path, 'w', encoding='utf-8').write(new_text)
        changed += 1
    print(f'Replaced in {changed} files.')


if __name__ == '__main__':
    main()
