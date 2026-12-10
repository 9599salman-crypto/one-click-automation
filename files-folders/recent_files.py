#!/usr/bin/env python3
"""One-click: list files modified in the last N days (newest first)."""
import os
import time


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    days = input('Days back (Enter = 7): ').strip()
    days = float(days) if days.replace('.', '', 1).isdigit() else 7.0
    cutoff = time.time() - days * 86400
    results = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__')]
        for name in names:
            full = os.path.join(root, name)
            try:
                mtime = os.path.getmtime(full)
                if mtime >= cutoff:
                    results.append((mtime, full))
            except OSError:
                pass
    results.sort(reverse=True)
    print(f'\n{len(results)} files modified in the last {days} days:\n')
    for mtime, path in results[:50]:
        stamp = time.strftime('%Y-%m-%d %H:%M', time.localtime(mtime))
        print(f'  {stamp}  {path}')


if __name__ == '__main__':
    main()
