#!/usr/bin/env python3
"""One-click: watch a website's status and log every change (Ctrl+C to stop)."""
import time
import urllib.request


def check(url):
    try:
        request = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status
    except Exception as exc:
        return f'ERR {exc.__class__.__name__}'


def main():
    url = input('URL to watch (Enter = https://github.com): ').strip() or 'https://github.com'
    interval = input('Seconds between checks (Enter = 30): ').strip()
    interval = int(interval) if interval.isdigit() else 30
    print(f'Watching {url} every {interval}s (Ctrl+C to stop)')
    last = None
    while True:
        status = check(url)
        stamp = time.strftime('%H:%M:%S')
        marker = '  <-- CHANGED' if last is not None and status != last else ''
        print(f'  {stamp}  {status}{marker}')
        last = status
        try:
            time.sleep(interval)
        except KeyboardInterrupt:
            print('\nStopped.')
            return


if __name__ == '__main__':
    main()
