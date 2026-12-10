#!/usr/bin/env python3
"""One-click: find duplicate files (same size + hash) in a folder tree."""
import hashlib
import os
import sys
from collections import defaultdict


def file_hash(path, chunk=1 << 20):
    sha = hashlib.sha256()
    try:
        with open(path, 'rb') as fh:
            while True:
                data = fh.read(chunk)
                if not data:
                    break
                sha.update(data)
        return sha.hexdigest()
    except OSError:
        return None


def main():
    folder = input('Folder to scan (Enter = current): ').strip() or '.'
    print('Scanning (hashing only files with the same size)...')
    by_size = defaultdict(list)
    for root, _dirs, names in os.walk(folder):
        for name in names:
            full = os.path.join(root, name)
            try:
                by_size[os.path.getsize(full)].append(full)
            except OSError:
                pass
    dupes = defaultdict(list)
    for size, paths in by_size.items():
        if len(paths) > 1 and size > 0:
            for path in paths:
                digest = file_hash(path)
                if digest:
                    dupes[digest].append(path)
    groups = [paths for paths in dupes.values() if len(paths) > 1]
    if not groups:
        print('No duplicates found.')
        return
    wasted = 0
    print(f'\n{len(groups)} duplicate groups:\n')
    for i, paths in enumerate(groups, 1):
        wasted += os.path.getsize(paths[0]) * (len(paths) - 1)
        print(f'Group {i}:')
        for path in paths:
            print(f'   {path}')
    print(f'\nSpace wasted: {wasted / (1024 * 1024):.1f} MB')
    print('Use delete_duplicates.py to clean them.')


if __name__ == '__main__':
    main()
