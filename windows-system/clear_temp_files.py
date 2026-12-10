#!/usr/bin/env python3
"""One-click: clear your user TEMP folder (asks first, shows space freed)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import shutil
    temp = os.path.expandvars(r'%TEMP%')
    freed = 0
    files = 0
    for root, dirs, names in os.walk(temp):
        for name in names:
            try:
                p = os.path.join(root, name)
                freed += os.path.getsize(p)
                files += 1
            except OSError:
                pass
    print(f'TEMP folder: {files} files, {freed / (1024 * 1024):.1f} MB.')
    answer = input('Delete them (locked files are skipped)? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    removed = 0
    for entry in os.listdir(temp):
        full = os.path.join(temp, entry)
        try:
            if os.path.isdir(full):
                shutil.rmtree(full, ignore_errors=True)
            else:
                os.remove(full)
            removed += 1
        except OSError:
            pass
    print(f'Removed {removed} top-level items. Locked files were skipped.')


if __name__ == '__main__':
    main()
