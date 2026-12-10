#!/usr/bin/env python3
"""One-click: traceroute to a host (tracert on Windows)."""
import os
import subprocess
import sys


def main():
    host = input('Host or IP: ').strip()
    if not host:
        sys.exit('No host given.')
    command = 'tracert' if os.name == 'nt' else 'traceroute'
    result = subprocess.run([command, host])
    if result.returncode != 0:
        print(f'{command} failed (is it installed? on Linux: sudo apt install traceroute)')


if __name__ == '__main__':
    main()
