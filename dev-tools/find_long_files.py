#!/usr/bin/env python3
"""One-click: list code files longer than N lines (refactor candidates)."""
import os


def main():
    folder = input('Project folder (Enter = current): ').strip() or '.'
    limit = input('Line limit (Enter = 500): ').strip()
    limit = int(limit) if limit.isdigit() else 500
    results = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__', '.venv')]
        for name in names:
            if os.path.splitext(name)[1] not in ('.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.go'):
                continue
            path = os.path.join(root, name)
            try:
                with open(path, encoding='utf-8', errors='ignore') as fh:
                    lines = sum(1 for _ in fh)
                if lines > limit:
                    results.append((lines, path))
            except OSError:
                pass
    results.sort(reverse=True)
    if not results:
        print(f'No files over {limit} lines. Nice.')
        return
    print(f'\nFiles over {limit} lines:')
    for lines, path in results:
        print(f'  {lines:>6}  {path}')


if __name__ == '__main__':
    main()
