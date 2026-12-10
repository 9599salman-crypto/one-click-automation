#!/usr/bin/env python3
"""One-click: list installed printers and which one is default."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    subprocess.run(['powershell', '-Command',
                    'Get-Printer | Format-Table Name, Default, PrinterStatus'])


if __name__ == '__main__':
    main()
