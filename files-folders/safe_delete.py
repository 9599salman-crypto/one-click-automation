#!/usr/bin/env python3
"""One-click: move files/folders to a local .trash folder instead of deleting."""
import os
import shutil
from datetime import datetime


def main():
    path = input('Path to trash: ').strip().strip('"')
    if not os.path.exists(path):
        print('Not found:', path)
        return
    trash = os.path.join(os.getcwd(), '.trash')
    os.makedirs(trash, exist_ok=True)
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    dst = os.path.join(trash, f'{stamp}_{os.path.basename(path)}')
    shutil.move(path, dst)
    print(f'Moved to {dst}')
    print('Restore: move it back. Empty .trash manually when sure.')


if __name__ == '__main__':
    main()
