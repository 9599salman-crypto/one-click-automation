#!/usr/bin/env python3
"""One-click: show free/used space for every drive (cross-platform)."""
import os
import shutil
import string
import sys


def drives():
    if os.name == 'nt':
        found = []
        for letter in string.ascii_uppercase:
            root = f'{letter}:\\'
            if os.path.exists(root):
                found.append(root)
        return found or ['C:\\']
    return ['/']


def main():
    print('\nDisk usage:\n')
    for root in drives():
        try:
            total, used, free = shutil.disk_usage(root)
        except (OSError, PermissionError) as exc:
            print(f'  {root:<10} inaccessible ({exc.__class__.__name__})')
            continue
        pct = used / total * 100 if total else 0
        bar = '#' * int(pct / 5)
        print(f'  {root:<10} {used / (1024**3):8.1f} GB used / {total / (1024**3):8.1f} GB '
              f'({pct:4.0f}%) {bar}')
        if pct > 90:
            print('            ^ LOW SPACE - run clear_temp_files.py or empty_recycle_bin.py')


if __name__ == '__main__':
    main()
