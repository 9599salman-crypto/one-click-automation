#!/usr/bin/env python3
"""One-click: open Disk Management (MMC snap-in)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only tool.')
        sys.exit(1)
    subprocess.Popen(['mmc', 'diskmgmt.msc'])
    print('Opened Disk Management.')


if __name__ == '__main__':
    main()
