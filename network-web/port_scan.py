#!/usr/bin/env python3
"""One-click: scan a port range on a host using parallel workers."""
import socket
import sys
from concurrent.futures import ThreadPoolExecutor


def probe(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1.0)
    open_ = sock.connect_ex((host, port)) == 0
    sock.close()
    return port, open_


def main():
    host = input('Host or IP: ').strip()
    start = input('First port (Enter = 1): ').strip()
    start = int(start) if start.isdigit() else 1
    end = input('Last port (Enter = 1024): ').strip()
    end = int(end) if end.isdigit() else 1024
    if end < start:
        start, end = end, start
    print(f'\nScanning ports {start}-{end} on {host}...\n')
    with ThreadPoolExecutor(max_workers=100) as pool:
        for port, open_ in pool.map(lambda p: probe(host, p), range(start, end + 1)):
            if open_:
                try:
                    service = socket.getservbyport(port)
                except OSError:
                    service = '?'
                print(f'  OPEN  {port:>5}  {service}')
    print('Scan complete.')


if __name__ == '__main__':
    main()
