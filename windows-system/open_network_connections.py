#!/usr/bin/env python3
"""One-click: open Network Connections (.cpl applet)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only tool.')
        sys.exit(1)
    subprocess.Popen(['control', 'ncpa.cpl'])
    print('Opened Network Connections.')


if __name__ == '__main__':
    main()
