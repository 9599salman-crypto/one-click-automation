#!/usr/bin/env python3
"""One-click: move all files from nested subfolders up to the top level."""
import os
import shutil
import sys


def main():
    folder = input('Folder to flatten (Enter = current): ').strip() or '.'
    files = []
    for root, _dirs, names in os.walk(folder):
        if os.path.abspath(root) != os.path.abspath(folder):
            files.extend(os.path.join(root, n) for n in names)
    if not files:
        print('No nested files found.')
        return
    print(f'{len(files)} nested files will move to {os.path.abspath(folder)}')
    if input('Proceed? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    moved = 0
    for src in files:
        base, ext = os.path.splitext(os.path.basename(src))
        dst = os.path.join(folder, base + ext)
        n = 1
        while os.path.exists(dst):
            dst = os.path.join(folder, f'{base}_{n}{ext}')
            n += 1
        shutil.move(src, dst)
        moved += 1
    print(f'Moved {moved} files up. Subfolders are now empty (remove them if you want).')


if __name__ == '__main__':
    main()
