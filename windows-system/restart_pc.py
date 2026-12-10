#!/usr/bin/env python3
"""One-click: restart the PC in 60 seconds (asks first, shows how to cancel)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    answer = input('Restart in 60 seconds? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    os.system('shutdown /r /t 60')
    print('Restarting in 60s. Run cancel_shutdown.py to abort.')


if __name__ == '__main__':
    main()
