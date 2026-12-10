#!/usr/bin/env python3
"""One-click: launch Windows Terminal.

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (wt.exe).')
        sys.exit(1)
    try:
        os.startfile('wt.exe')
        print('Opened Windows Terminal.')
    except OSError:
        print('Could not find wt.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
