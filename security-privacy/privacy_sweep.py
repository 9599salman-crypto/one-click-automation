#!/usr/bin/env python3
"""One-click: privacy quick-sweep - flush DNS, clear temp, clear Recycle Bin.

Each step asks individually. Windows only.
"""
import os
import shutil
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only sweep.')
        sys.exit(1)
    print('Privacy sweep - each step asks before acting.\n')
    if input('1) Flush DNS cache? [y/N]: ').strip().lower().startswith('y'):
        subprocess.run(['ipconfig', '/flushdns'])
    if input('2) Clear user TEMP folder? [y/N]: ').strip().lower().startswith('y'):
        temp = os.path.expandvars(r'%TEMP%')
        removed = 0
        for entry in os.listdir(temp):
            full = os.path.join(temp, entry)
            try:
                shutil.rmtree(full, ignore_errors=True) if os.path.isdir(full) else os.remove(full)
                removed += 1
            except OSError:
                pass
        print(f'   removed {removed} items (locked files skipped)')
    if input('3) Empty Recycle Bin? [y/N]: ').strip().lower().startswith('y'):
        subprocess.run(['powershell', '-Command',
                        'Clear-RecycleBin -Force -ErrorAction SilentlyContinue'])
        print('   done')
    print('\nSweep finished.')


if __name__ == '__main__':
    main()
