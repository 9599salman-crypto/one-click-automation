#!/usr/bin/env python3
"""One-click: current weather for any city (wttr.in, no API key)."""
import sys
import urllib.request


def main():
    city = input('City (Enter = auto-detect): ').strip().replace(' ', '+')
    url = f'https://wttr.in/{city}?format=3' if city else 'https://wttr.in/?format=3'
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'curl/8.0'})
        print(urllib.request.urlopen(request, timeout=15).read().decode())
    except OSError:
        sys.exit('Weather service unreachable.')
    if input('\nFull forecast too? [y/N]: ').strip().lower().startswith('y'):
        full = f'https://wttr.in/{city}?format=v2' if city else 'https://wttr.in/?format=v2'
        try:
            request = urllib.request.Request(full, headers={'User-Agent': 'curl/8.0'})
            print(urllib.request.urlopen(request, timeout=15).read().decode())
        except OSError:
            print('(forecast unavailable)')


if __name__ == '__main__':
    main()
