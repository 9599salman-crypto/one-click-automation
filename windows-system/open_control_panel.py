#!/usr/bin/env python3
"""One-click: launch Control Panel.

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (control.exe).')
        sys.exit(1)
    try:
        os.startfile('control.exe')
        print('Opened Control Panel.')
    except OSError:
        print('Could not find control.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
