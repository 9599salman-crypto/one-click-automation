#!/usr/bin/env python3
"""One-click: put the PC to sleep (asks first)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    answer = input('Sleep the PC now? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    os.system('rundll32.exe powrprof.dll,SetSuspendState 0,1,0')


if __name__ == '__main__':
    main()
