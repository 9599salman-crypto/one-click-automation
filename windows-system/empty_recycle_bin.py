#!/usr/bin/env python3
"""One-click: empty the Recycle Bin (asks first)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    answer = input('Empty the Recycle Bin? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    subprocess.run(['powershell', '-Command',
                    'Clear-RecycleBin -Force -ErrorAction SilentlyContinue'])
    print('Recycle Bin emptied.')


if __name__ == '__main__':
    main()
