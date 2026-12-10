#!/usr/bin/env python3
"""One-click: run a tiny local webhook receiver that prints every request.

Give http://127.0.0.1:9000/hook to the service you are testing.
Ctrl+C to stop.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class HookHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self._show()

    def do_POST(self):
        length = int(self.headers.get('content-length', 0))
        body = self.rfile.read(length).decode('utf-8', errors='replace') if length else ''
        self._show(body)

    def _show(self, body=''):
        print(f'\n=== {self.command} {self.path} ===')
        for key, value in self.headers.items():
            print(f'  {key}: {value[:80]}')
        if body:
            try:
                print(json.dumps(json.loads(body), indent=2)[:1500])
            except json.JSONDecodeError:
                print(' ', body[:1000])
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{"ok": true}')

    def log_message(self, *_args):
        pass


def main():
    port = input('Port (Enter = 9000): ').strip()
    port = int(port) if port.isdigit() else 9000
    print(f'Webhook receiver on http://127.0.0.1:{port}/hook - waiting for requests (Ctrl+C to stop)')
    try:
        HTTPServer(('127.0.0.1', port), HookHandler).serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')


if __name__ == '__main__':
    main()
