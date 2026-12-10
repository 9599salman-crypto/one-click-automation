#!/usr/bin/env python3
"""One-click: show saved Wi-Fi names and their passwords (Windows)."""
import os
import re
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only (netsh).')
        sys.exit(1)
    print('This reveals Wi-Fi passwords saved on this PC. Use on your own machine.')
    result = subprocess.run(['netsh', 'wlan', 'show', 'profiles'],
                            capture_output=True, text=True)
    profiles = re.findall(r'All User Profile\s*:\s*(.+)', result.stdout)
    if not profiles:
        print('No saved Wi-Fi profiles found.')
        return
    print()
    for profile in profiles:
        name = profile.strip()
        detail = subprocess.run(['netsh', 'wlan', 'show', 'profile', f'name={name}',
                                 'key=clear'], capture_output=True, text=True)
        match = re.search(r'Key Content\s*:\s*(.+)', detail.stdout)
        password = match.group(1).strip() if match else '(no password / open network)'
        print(f'  {name:<30} {password}')


if __name__ == '__main__':
    main()
