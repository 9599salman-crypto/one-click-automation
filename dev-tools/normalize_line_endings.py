#!/usr/bin/env python3
"""One-click: convert CRLF to LF in code/text files of a project."""
import os
import sys

EXTS = {'.py', '.js', '.ts', '.jsx', '.tsx', '.html', '.css', '.md', '.txt',
        '.json', '.yaml', '.yml', '.sh', '.sql', '.csv'}


def main():
    folder = input('Project folder (Enter = current): ').strip() or '.'
    changed = 0
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__', '.venv')]
        for name in names:
            if os.path.splitext(name)[1].lower() not in EXTS:
                continue
            path = os.path.join(root, name)
            try:
                raw = open(path, 'rb').read()
            except OSError:
                continue
            if b'\r\n' in raw:
                open(path, 'wb').write(raw.replace(b'\r\n', b'\n'))
                changed += 1
                print('  fixed', path)
    print(f'{changed} files normalized to LF.')


if __name__ == '__main__':
    main()
