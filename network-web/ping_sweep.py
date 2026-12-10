#!/usr/bin/env python3
"""One-click: see which hosts on your LAN respond to ping (e.g. 192.168.1.x)."""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def ping(ip):
    flag = '-n' if os.name == 'nt' else '-c'
    timeout = '-w' if os.name == 'nt' else '-W'
    value = '500' if os.name == 'nt' else '1'
    result = subprocess.run(['ping', flag, '1', timeout, value, ip],
                            capture_output=True, text=True)
    return ip, result.returncode == 0


def main():
    base = input('Network base e.g. 192.168.1 (Enter = 192.168.1): ').strip() or '192.168.1'
    print(f'Sweeping {base}.1 - {base}.254 ...\n')
    targets = [f'{base}.{n}' for n in range(1, 255)]
    alive = []
    with ThreadPoolExecutor(max_workers=60) as pool:
        for ip, ok in pool.map(ping, targets):
            if ok:
                alive.append(ip)
                print('  UP ', ip)
    print(f'\n{len(alive)} hosts answered.')


if __name__ == '__main__':
    main()
