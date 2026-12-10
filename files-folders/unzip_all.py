#!/usr/bin/env python3
"""One-click: extract every .zip in a folder into its own subfolder."""
import os
import zipfile


def main():
    folder = input('Folder with zips (Enter = current): ').strip() or '.'
    zips = [f for f in os.listdir(folder) if f.lower().endswith('.zip')]
    if not zips:
        print('No zip files found.')
        return
    for name in zips:
        src = os.path.join(folder, name)
        dest = os.path.join(folder, os.path.splitext(name)[0])
        print(f'  {name} -> {dest}')
        try:
            with zipfile.ZipFile(src) as zf:
                zf.extractall(dest)
        except zipfile.BadZipFile:
            print('    (bad zip - skipped)')
    print('Done.')


if __name__ == '__main__':
    main()
