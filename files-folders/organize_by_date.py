#!/usr/bin/env python3
"""One-click: sort files into year-month folders by modified date."""
import os
import shutil
import sys
from datetime import datetime


def main():
    folder = _ask_path('Folder to sort', '.')
    if not os.path.isdir(folder):
        print('Folder not found:', folder)
        sys.exit(1)
    moves = []
    for name in os.listdir(folder):
        full = os.path.join(folder, name)
        if not os.path.isfile(full):
            continue
        stamp = datetime.fromtimestamp(os.path.getmtime(full))
        moves.append((full, os.path.join(folder, stamp.strftime('%Y-%m'), name)))
    if not moves:
        print('No loose files to sort.')
        return
    print(f'{len(moves)} files -> year-month folders.')
    if input('Proceed? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for src, dst in moves:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(src, dst)
    print('Done.')


def _ask_path(prompt, default='.'):
    return input(f'{prompt} (Enter = {default}): ').strip() or default


if __name__ == '__main__':
    main()
