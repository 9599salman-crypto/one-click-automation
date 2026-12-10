#!/usr/bin/env python3
"""One-click: merge folder B into folder A (name conflicts get _1 suffixes)."""
import os
import shutil


def main():
    a = input('Folder A (keep): ').strip()
    b = input('Folder B (move into A, then it becomes empty): ').strip()
    if not (os.path.isdir(a) and os.path.isdir(b)):
        print('Both folders must exist.')
        return
    count = 0
    for root, _dirs, names in os.walk(b):
        for name in names:
            src = os.path.join(root, name)
            rel = os.path.relpath(src, b)
            dst = os.path.join(a, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst):
                stem, ext = os.path.splitext(dst)
                n = 1
                while os.path.exists(dst):
                    dst = f'{stem}_{n}{ext}'
                    n += 1
            shutil.move(src, dst)
            count += 1
    print(f'Moved {count} files. Folder B is now empty (delete it when ready).')


if __name__ == '__main__':
    main()
