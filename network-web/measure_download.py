#!/usr/bin/env python3
"""One-click: measure download speed of any URL (MB/s)."""
import sys
import time
import urllib.request


def main():
    url = input('File URL to download (Enter = Cloudflare 10MB test): ').strip()
    if not url:
        url = 'https://speed.cloudflare.com/__down?bytes=10000000'
    print('Downloading...')
    start = time.time()
    received = 0
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            while True:
                chunk = response.read(65536)
                if not chunk:
                    break
                received += len(chunk)
    except OSError as exc:
        sys.exit(f'Download failed: {exc}')
    elapsed = time.time() - start
    if elapsed <= 0 or received == 0:
        print('No data received.')
        return
    speed = received / elapsed / (1024 * 1024)
    print(f'{received / (1024 * 1024):.1f} MB in {elapsed:.1f}s -> {speed:.2f} MB/s '
          f'(~{speed * 8:.0f} Mbit/s)')


if __name__ == '__main__':
    main()
