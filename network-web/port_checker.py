#!/usr/bin/env python3
"""One-click: check whether common ports are open on a host."""
import socket
import sys

COMMON = [(80, 'HTTP'), (443, 'HTTPS'), (22, 'SSH'), (21, 'FTP'),
          (3306, 'MySQL'), (5432, 'PostgreSQL'), (6379, 'Redis'),
          (8080, 'HTTP-alt'), (25, 'SMTP'), (3389, 'RDP')]


def main():
    host = input('Host or IP: ').strip()
    if not host:
        sys.exit('No host given.')
    print(f'\nChecking {host}...\n')
    for port, label in COMMON:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.5)
        result = sock.connect_ex((host, port))
        sock.close()
        state = 'OPEN  ' if result == 0 else 'closed'
        print(f'  {port:>5}  {label:<12} {state}')


if __name__ == '__main__':
    main()
