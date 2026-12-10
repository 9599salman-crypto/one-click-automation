#!/usr/bin/env python3
"""One-click: abort a pending shutdown/restart countdown."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    result = os.system('shutdown /a')
    if result == 0:
        print('Pending shutdown cancelled.')
    else:
        print('No pending shutdown found.')


if __name__ == '__main__':
    main()
