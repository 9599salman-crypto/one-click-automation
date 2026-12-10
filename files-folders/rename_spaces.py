#!/usr/bin/env python3
"""One-click: replace spaces in filenames with underscores (recursive, asks first)."""
import os


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    renames = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for name in names:
            if ' ' in name:
                renames.append((os.path.join(root, name),
                                os.path.join(root, name.replace(' ', '_'))))
    if not renames:
        print('No filenames with spaces found.')
        return
    print(f'{len(renames)} files to rename, e.g.:')
    for src, dst in renames[:10]:
        print(f'  {os.path.basename(src)} -> {os.path.basename(dst)}')
    if input('Proceed? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for src, dst in renames:
        os.rename(src, dst)
    print('Done.')


if __name__ == '__main__':
    main()
