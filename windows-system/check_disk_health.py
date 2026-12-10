#!/usr/bin/env python3
"""One-click: show physical disk health status (SMART via PowerShell)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    subprocess.run(['powershell', '-Command',
                    'Get-PhysicalDisk | Format-Table FriendlyName, '
                    'HealthStatus, OperationalStatus, MediaType'])


if __name__ == '__main__':
    main()
