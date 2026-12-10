#!/usr/bin/env python3
"""One-click: launch Disk Cleanup.

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (cleanmgr.exe).')
        sys.exit(1)
    try:
        os.startfile('cleanmgr.exe')
        print('Opened Disk Cleanup.')
    except OSError:
        print('Could not find cleanmgr.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
