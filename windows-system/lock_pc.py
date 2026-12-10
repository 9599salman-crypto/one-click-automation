#!/usr/bin/env python3
"""One-click: lock the PC immediately (same as Win+L)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    os.system('rundll32.exe user32.dll,LockWorkStation')


if __name__ == '__main__':
    main()
