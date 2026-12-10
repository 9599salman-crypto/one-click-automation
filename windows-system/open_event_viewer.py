#!/usr/bin/env python3
"""One-click: open Event Viewer (MMC snap-in)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only tool.')
        sys.exit(1)
    subprocess.Popen(['mmc', 'eventvwr.msc'])
    print('Opened Event Viewer.')


if __name__ == '__main__':
    main()
