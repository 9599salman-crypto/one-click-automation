#!/usr/bin/env python3
"""One-click: look up details (ISP, city, country) for an IP address."""
import json
import sys
import urllib.request


def main():
    ip = input('IP address (Enter = your own): ').strip()
    url = 'https://ipinfo.io/json' if not ip else f'https://ipinfo.io/{ip}/json'
    try:
        data = json.load(urllib.request.urlopen(url, timeout=10))
    except OSError:
        sys.exit('Lookup failed - check the IP or your connection.')
    for key in ('ip', 'hostname', 'city', 'region', 'country', 'org', 'timezone'):
        if data.get(key):
            print(f'  {key:<9}: {data[key]}')


if __name__ == '__main__':
    main()
