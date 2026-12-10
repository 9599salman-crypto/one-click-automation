#!/usr/bin/env python3
"""One-click: find empty folders (optionally delete them)."""
import os


def main():
    folder = input('Folder to scan (Enter = current): ').strip() or '.'
    empty = []
    for root, dirs, names in os.walk(folder, topdown=False):
        if not dirs and not names and os.path.abspath(root) != os.path.abspath(folder):
            empty.append(root)
    if not empty:
        print('No empty folders found.')
        return
    print(f'\n{len(empty)} empty folders:')
    for path in empty:
        print(f'  {path}')
    if input('\nDelete them? Type YES: ').strip().upper() != 'YES':
        print('Cancelled - nothing deleted.')
        return
    for path in empty:
        try:
            os.rmdir(path)
        except OSError:
            print(f'  could not remove {path}')
    print('Done.')


if __name__ == '__main__':
    main()
