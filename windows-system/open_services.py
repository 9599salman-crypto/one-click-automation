#!/usr/bin/env python3
"""One-click: open Services Manager (MMC snap-in)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only tool.')
        sys.exit(1)
    subprocess.Popen(['mmc', 'services.msc'])
    print('Opened Services Manager.')


if __name__ == '__main__':
    main()
