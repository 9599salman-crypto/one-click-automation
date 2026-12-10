#!/usr/bin/env python3
"""One-click: hide/unhide a folder on Windows (attrib +h - basic privacy only)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only (attrib).')
        sys.exit(1)
    folder = input('Folder to hide/unhide: ').strip().strip('"')
    if not os.path.isdir(folder):
        print('Folder not found:', folder)
        sys.exit(1)
    hidden = bool(os.stat(folder).st_file_attributes & 0x2)
    action = '-h' if hidden else '+h'
    state = 'VISIBLE' if hidden else 'HIDDEN'
    confirm = input(f'Folder is {state}. Make it {"visible" if not hidden else "hidden"}? [Y/n]: ').strip().lower()
    if confirm in ('n', 'no'):
        print('Cancelled.')
        return
    subprocess.run(['attrib', action, os.path.abspath(folder)])
    print(f'Folder is now {"visible" if hidden else "hidden"} '
          f'(hidden folders show with View > Hidden items in Explorer).')


if __name__ == '__main__':
    main()
