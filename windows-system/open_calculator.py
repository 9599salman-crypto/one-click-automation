#!/usr/bin/env python3
"""One-click: launch Calculator.

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (calc.exe).')
        sys.exit(1)
    try:
        os.startfile('calc.exe')
        print('Opened Calculator.')
    except OSError:
        print('Could not find calc.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
