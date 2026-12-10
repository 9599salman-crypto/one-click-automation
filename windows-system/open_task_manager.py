#!/usr/bin/env python3
"""One-click: launch Task Manager.

Windows: double-runnable. Other systems print a friendly note.
"""
import os
import sys


def main():
    if os.name != 'nt':
        print('This launcher is Windows-only (taskmgr.exe).')
        sys.exit(1)
    try:
        os.startfile('taskmgr.exe')
        print('Opened Task Manager.')
    except OSError:
        print('Could not find taskmgr.exe - it may not be installed.')
        sys.exit(1)


if __name__ == '__main__':
    main()
