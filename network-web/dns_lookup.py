#!/usr/bin/env python3
"""One-click: resolve a domain to IPs (and try reverse lookup)."""
import socket
import sys


def main():
    domain = input('Domain (e.g. github.com): ').strip()
    if not domain:
        sys.exit('No domain given.')
    try:
        infos = socket.getaddrinfo(domain, None)
    except OSError as exc:
        sys.exit(f'Resolution failed: {exc}')
    ips = sorted({info[4][0] for info in infos})
    print(f'\n{domain} resolves to:')
    for ip in ips:
        print('  ', ip)
    try:
        name, _aliases, _addresses = socket.gethostbyaddr(ips[0])
        print('  reverse name:', name)
    except OSError:
        print('  reverse name: (none)')


if __name__ == '__main__':
    main()
