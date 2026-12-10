#!/usr/bin/env python3
"""One-click: show Windows service status (running/stopped table)."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only (Get-Service).')
        sys.exit(1)
    query = input('Filter by name (Enter = all): ').strip()
    command = 'Get-Service'
    if query:
        command = f"Get-Service -Name '*{query}*'"
    subprocess.run(['powershell', '-Command',
                    command + ' | Sort-Object Status | Format-Table -AutoSize '
                              'Status, Name, DisplayName'])
    print('Tip: start/stop via admin PowerShell: Start-Service / Stop-Service.')


if __name__ == '__main__':
    main()
