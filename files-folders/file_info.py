#!/usr/bin/env python3
"""One-click: show full info about a file (size, created, modified, type)."""
import os
import sys
from datetime import datetime


def main():
    path = input('File path: ').strip().strip('"')
    if not os.path.isfile(path):
        print('File not found:', path)
        sys.exit(1)
    size = os.path.getsize(path)
    stat = os.stat(path)
    print('\nFile   :', os.path.abspath(path))
    print(f'Size   : {size:,} bytes ({size / (1024 * 1024):.2f} MB)')
    print(f'Created: {datetime.fromtimestamp(stat.st_ctime):%Y-%m-%d %H:%M:%S}')
    print(f'Modified: {datetime.fromtimestamp(stat.st_mtime):%Y-%m-%d %H:%M:%S}')
    print(f'Type   : {os.path.splitext(path)[1] or "(no extension)"}')
    print('Readable:', os.access(path, os.R_OK), '| Writable:', os.access(path, os.W_OK))


if __name__ == '__main__':
    main()
