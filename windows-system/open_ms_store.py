#!/usr/bin/env python3
"""One-click: open the Microsoft Store."""
import os
import sys


def main():
    if os.name != 'nt':
        print('Windows-only.')
        sys.exit(1)
    os.startfile('ms-windows-store:')
    print('Microsoft Store opened.')


if __name__ == '__main__':
    main()
