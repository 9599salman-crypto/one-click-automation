#!/usr/bin/env python3
"""One-click: delete duplicate files, keeping one copy per group (asks first)."""
import hashlib
import os
import sys
from collections import defaultdict


def file_hash(path):
    sha = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            sha.update(chunk)
    return sha.hexdigest()


def main():
    folder = input('Folder to scan (Enter = current): ').strip() or '.'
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
                try:
                    dupes[file_hash(path)].append(path)
                except OSError:
                    pass
    groups = [sorted(paths) for paths in dupes.values() if len(paths) > 1]
    if not groups:
        print('No duplicates found.')
        return
    to_delete = []
    for paths in groups:
        keep, extras = paths[0], paths[1:]
        print(f'\nKEEP   {keep}')
        for extra in extras:
            print(f'DROP   {extra}')
            to_delete.append(extra)
    print(f'\nWill delete {len(to_delete)} files, keeping one copy of each.')
    if input('Type YES to delete: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    removed = 0
    for path in to_delete:
        try:
            os.remove(path)
            removed += 1
        except OSError as exc:
            print(f'  could not remove {path}: {exc.__class__.__name__}')
    print(f'Deleted {removed} duplicates.')


if __name__ == '__main__':
    main()
