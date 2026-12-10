#!/usr/bin/env python3
"""One-click: open Windows Settings (optionally a deep link like ms-settings:display)."""
import os
import sys

PAGES = {
    '': 'ms-settings:',
    'display': 'ms-settings:display',
    'sound': 'ms-settings:sound',
    'network': 'ms-settings:network',
    'bluetooth': 'ms-settings:bluetooth',
    'apps': 'ms-settings:appsfeatures',
    'startup': 'ms-settings:startupapps',
    'power': 'ms-settings:powersleep',
    'update': 'ms-settings:windowsupdate',
    'privacy': 'ms-settings:privacy',
    'about': 'ms-settings:about',
}


def main():
    if os.name != 'nt':
        print('Windows-only.')
        sys.exit(1)
    print('Known pages:', ', '.join(k for k in PAGES if k) or '(none)')
    page = input('Page name (Enter = main Settings): ').strip().lower()
    target = PAGES.get(page, 'ms-settings:')
    os.startfile(target)
    print('Opened', target)


if __name__ == '__main__':
    main()
