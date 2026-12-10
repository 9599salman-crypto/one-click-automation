#!/usr/bin/env python3
"""One-click: connect to a saved Wi-Fi network by name."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    name = input('Wi-Fi network name (SSID): ').strip()
    if not name:
        print('No name given.')
        return
    result = subprocess.run(['netsh', 'wlan', 'connect', f'name={name}'],
                            capture_output=True, text=True)
    output = result.stdout + result.stderr
    print(output.strip() or 'Connection attempt sent.')
    if 'successfully' in output.lower():
        print('Connected (or already connecting).')


if __name__ == '__main__':
    main()
