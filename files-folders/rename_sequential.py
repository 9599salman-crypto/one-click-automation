#!/usr/bin/env python3
"""One-click: rename files to 001.jpg, 002.jpg ... keeping extension order."""
import os


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    ext = input('Extension filter (Enter = all): ').strip().lower()
    start = input('Start number (Enter = 1): ').strip()
    start = int(start) if start.isdigit() else 1
    files = sorted(f for f in os.listdir(folder)
                   if os.path.isfile(os.path.join(folder, f))
                   and (not ext or f.lower().endswith(ext)))
    if not files:
        print('No matching files.')
        return
    width = len(str(start + len(files) - 1))
    if input(f'Rename {len(files)} files to {start:0{width}d}...? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for i, name in enumerate(files, start):
        src = os.path.join(folder, name)
        dst = os.path.join(folder, f'{i:0{width}d}{os.path.splitext(name)[1]}')
        if os.path.abspath(src) != os.path.abspath(dst):
            os.rename(src, dst)
    print('Done.')


if __name__ == '__main__':
    main()
