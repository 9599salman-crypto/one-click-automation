#!/usr/bin/env python3
"""One-click: share a folder over your LAN with a one-line HTTP server."""
import socket
import subprocess
import sys
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial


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
    folder = input('Folder to share (Enter = current): ').strip() or '.'
    port = input('Port (Enter = 8000): ').strip()
    port = int(port) if port.isdigit() else 8000
    print(f'\nSharing {folder}')
    print(f'  On this PC : http://localhost:{port}')
    print(f'  On your LAN: http://{lan_ip()}:{port}')
    print('Ctrl+C to stop.\n')
    handler = partial(SimpleHTTPRequestHandler, directory=folder)
    try:
        ThreadingHTTPServer(('0.0.0.0', port), handler).serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')
    except PermissionError:
        sys.exit('Port busy or blocked - try another port.')


if __name__ == '__main__':
    main()
