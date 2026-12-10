#!/usr/bin/env python3
"""One-click: create a System Restore point (needs admin + restore points enabled)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    answer = input('Create a restore point now? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    result = subprocess.run(['powershell', '-Command',
                             'Checkpoint-Computer -Description "Manual point" '
                             '-RestorePointType "MODIFY_SETTINGS"'],
                            capture_output=True, text=True)
    print(result.stdout or 'Restore point requested (errors: ' + result.stderr[:200] + ')')


if __name__ == '__main__':
    main()
