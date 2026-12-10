#!/usr/bin/env python3
"""One-click: open Registry Editor (asks first - registry is sensitive)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('Windows-only.')
        sys.exit(1)
    print('You are opening regedit. Wrong edits can break Windows.')
    answer = input('Continue? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    os.startfile('regedit.exe')
    print('Registry Editor opened.')


if __name__ == '__main__':
    main()
