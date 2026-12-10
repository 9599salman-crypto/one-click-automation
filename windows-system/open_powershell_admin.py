#!/usr/bin/env python3
"""One-click: open an ADMIN PowerShell window (UAC prompt appears)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only.')
        sys.exit(1)
    print('Requesting admin PowerShell (accept the UAC prompt)...')
    subprocess.run(['powershell', '-Command',
                    'Start-Process powershell -Verb RunAs'])
    print('If a UAC prompt appeared, an admin PowerShell is opening.')


if __name__ == '__main__':
    main()
