#!/usr/bin/env python3
"""One-click: raw WHOIS lookup for a domain (query on port 43)."""
import socket
import sys


def whois(domain):
    server = 'whois.iana.org'
    for _ in range(3):
        with socket.create_connection((server, 43), timeout=10) as sock:
            sock.sendall((domain + '\r\n').encode())
            chunks = []
            while True:
                data = sock.recv(4096)
                if not data:
                    break
                chunks.append(data.decode('utf-8', errors='ignore'))
        text = '\n'.join(chunks)
        for line in text.splitlines():
            if line.lower().startswith('whois:'):
                server = line.split(':', 1)[1].strip()
                break
        else:
            return text
    return text


def main():
    domain = input('Domain (e.g. example.com): ').strip()
    if not domain:
        sys.exit('No domain given.')
    try:
        text = whois(domain)
    except OSError as exc:
        sys.exit(f'WHOIS failed: {exc}')
    interesting = ('domain name', 'registrar', 'creation date', 'expiry',
                   'expiration', 'name server', 'status')
    for line in text.splitlines():
        if any(key in line.lower() for key in interesting):
            print(line[:100])


if __name__ == '__main__':
    main()
