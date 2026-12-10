#!/usr/bin/env python3
"""One-click: list the biggest files in a folder tree."""
import os


def main():
    folder = input('Folder to scan (Enter = current): ').strip() or '.'
    count = input('How many files (Enter = 20): ').strip()
    count = int(count) if count.isdigit() else 20
    results = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__', '.venv')]
        for name in names:
            full = os.path.join(root, name)
            try:
                results.append((os.path.getsize(full), full))
            except OSError:
                pass
    results.sort(reverse=True)
    print(f'\nTop {count} biggest files:\n')
    for size, path in results[:count]:
        print(f'  {size / (1024 * 1024):10.1f} MB  {path}')


if __name__ == '__main__':
    main()
