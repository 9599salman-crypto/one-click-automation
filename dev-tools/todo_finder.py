#!/usr/bin/env python3
"""One-click: find all TODO/FIXME/XXX/HACK comments in a project."""
import os
import re

SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'dist', 'build'}
TEXT_EXTS = {'.py', '.js', '.ts', '.jsx', '.tsx', '.go', '.rs', '.java', '.rb',
             '.html', '.css', '.md', '.txt', '.yaml', '.yml', '.sql', '.sh'}
PATTERN = re.compile(r'\b(TODO|FIXME|XXX|HACK)\b[:\s]?(.*)', re.IGNORECASE)


def main():
    folder = input('Project folder (Enter = current): ').strip() or '.'
    hits = 0
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            if os.path.splitext(name)[1].lower() not in TEXT_EXTS:
                continue
            path = os.path.join(root, name)
            try:
                with open(path, encoding='utf-8', errors='ignore') as fh:
                    for i, line in enumerate(fh, 1):
                        match = PATTERN.search(line)
                        if match:
                            hits += 1
                            print(f'{path}:{i}: {match.group(1)} {match.group(2)[:60]}')
            except OSError:
                pass
    print(f'\n{hits} markers found.')


if __name__ == '__main__':
    main()
