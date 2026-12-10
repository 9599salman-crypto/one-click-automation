#!/usr/bin/env python3
"""One-click: launch Performance Monitor.

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (perfmon.exe).')
        sys.exit(1)
    try:
        os.startfile('perfmon.exe')
        print('Opened Performance Monitor.')
    except OSError:
        print('Could not find perfmon.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
