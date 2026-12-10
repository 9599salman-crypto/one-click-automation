#!/usr/bin/env python3
"""One-click: open Sound Settings (.cpl applet)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only tool.')
        sys.exit(1)
    subprocess.Popen(['control', 'mmsys.cpl'])
    print('Opened Sound Settings.')


if __name__ == '__main__':
    main()
