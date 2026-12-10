#!/usr/bin/env python3
"""One-click: show the OEM Windows product key baked into your machine."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    query = ("(Get-WmiObject -query "
             "'select * from SoftwareLicensingService').OA3xOriginalProductKey")
    result = subprocess.run(['powershell', '-Command', query],
                            capture_output=True, text=True)
    key = result.stdout.strip()
    if key:
        print('Windows product key:', key)
    else:
        print('No OEM key found (retail/digital license machines report none).')


if __name__ == '__main__':
    main()
