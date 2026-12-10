#!/usr/bin/env python3
"""One-click: status table for a list of websites (paste many URLs)."""
import urllib.request


def main():
    print('Paste URLs, one per line. Empty line to check:')
    urls = []
    while True:
        line = input().strip()
        if not line:
            break
        if not line.startswith(('http://', 'https://')):
            line = 'https://' + line
        urls.append(line)
    if not urls:
        print('No URLs given.')
        return
    print(f'\n{"STATUS":<10} {"CODE":<6} SITE')
    for url in urls:
        try:
            request = urllib.request.Request(url, method='HEAD',
                                             headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(request, timeout=10) as response:
                code = response.status
                state = 'UP' if code < 400 else 'WARN'
        except Exception as exc:
            state, code = 'DOWN', exc.__class__.__name__
        print(f'{state:<10} {str(code):<6} {url}')


if __name__ == '__main__':
    main()
