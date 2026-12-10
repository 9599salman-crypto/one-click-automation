#!/usr/bin/env python3
"""One-click: generate INDEX.md listing every file in a folder tree."""
import os
from datetime import datetime


def main():
    folder = input('Folder to index (Enter = current): ').strip() or '.'
    lines = [f'# Index of {os.path.abspath(folder)}',
             f'Generated: {datetime.now():%Y-%m-%d %H:%M}', '']
    total = 0
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__')]
        rel = os.path.relpath(root, folder)
        if rel != '.':
            lines.append(f'\n## {rel}')
        for name in sorted(names):
            full = os.path.join(root, name)
            try:
                size = os.path.getsize(full) / 1024
                lines.append(f'- {name} ({size:.1f} KB)')
                total += 1
            except OSError:
                pass
    out = os.path.join(folder, 'INDEX.md')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    print(f'Indexed {total} files -> {out}')


if __name__ == '__main__':
    main()
