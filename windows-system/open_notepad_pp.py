#!/usr/bin/env python3
"""One-click: launch Notepad++ (if installed).

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (notepad++.exe).')
        sys.exit(1)
    try:
        os.startfile('notepad++.exe')
        print('Opened Notepad++ (if installed).')
    except OSError:
        print('Could not find notepad++.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
