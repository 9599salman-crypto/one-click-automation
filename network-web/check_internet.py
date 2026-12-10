#!/usr/bin/env python3
"""One-click: check if the internet is reachable (ping + HTTP probe)."""
import os
import platform
import socket
import subprocess
import urllib.request


def main():
    flag = '-n' if os.name == 'nt' else '-c'
    count = '2' if os.name == 'nt' else '2'
    print('Pinging 1.1.1.1 ...')
    result = subprocess.run(['ping', flag, count, '1.1.1.1'],
                            capture_output=True, text=True)
    ping_ok = result.returncode == 0
    print('  ping    :', 'OK' if ping_ok else 'FAILED')
    print('Probing https://www.google.com ...')
    try:
        with urllib.request.urlopen('https://www.google.com/generate_204', timeout=8):
            http_ok = True
    except OSError:
        http_ok = False
    print('  https   :', 'OK' if http_ok else 'FAILED')
    host = platform.node() or 'this machine'
    try:
        print('  DNS     :', socket.gethostbyname('example.com'))
    except OSError:
        print('  DNS     : FAILED')
    if ping_ok and http_ok:
        print('\nInternet is up.')
    elif http_ok:
        print('\nInternet is up (ICMP ping blocked, common on some networks).')
    else:
        print('\nInternet appears DOWN. Restart router or check Wi-Fi.')


if __name__ == '__main__':
    main()
