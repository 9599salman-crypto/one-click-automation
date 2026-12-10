#!/usr/bin/env python3
"""One-click: rename all files in a folder to lowercase (asks first)."""
import os


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    renames = []
    for name in os.listdir(folder):
        src = os.path.join(folder, name)
        dst = os.path.join(folder, name.lower())
        if os.path.isfile(src) and name != name.lower():
            renames.append((src, dst))
    if not renames:
        print('Everything is already lowercase.')
        return
    for src, dst in renames[:20]:
        print(f'  {os.path.basename(src)} -> {os.path.basename(dst)}')
    if input(f'Rename {len(renames)} files? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for src, dst in renames:
        if os.path.exists(dst):
            print(f'  skipped {os.path.basename(src)} (target exists)')
            continue
        os.rename(src, dst)
    print('Done.')


if __name__ == '__main__':
    main()
