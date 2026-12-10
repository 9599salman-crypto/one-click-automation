#!/usr/bin/env python3
"""One-click: serve ONE file to your LAN with a download link."""
import socket
import sys
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path


def lan_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(('8.8.8.8', 80))
        return sock.getsockname()[0]
    except OSError:
        return '127.0.0.1'
    finally:
        sock.close()


def main():
    file_path = Path(input('File to share: ').strip().strip('"'))
    if not file_path.is_file():
        sys.exit('File not found.')
    port = input('Port (Enter = 8888): ').strip()
    port = int(port) if port.isdigit() else 8888
    handler = partial(SimpleHTTPRequestHandler, directory=str(file_path.parent))
    print(f'\nDownload link on this network:  http://{lan_ip()}:{port}/{file_path.name}')
    print('Ctrl+C to stop sharing.\n')
    try:
        HTTPServer(('0.0.0.0', port), handler).serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')


if __name__ == '__main__':
    main()
