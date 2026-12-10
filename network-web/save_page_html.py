#!/usr/bin/env python3
"""One-click: save a web page's HTML for offline reading."""
import os
import sys
import urllib.request


def main():
    url = input('Page URL: ').strip()
    if not url:
        sys.exit('No URL given.')
    name = os.path.basename(url.split('?')[0]) or 'page.html'
    if not name.endswith('.html'):
        name += '.html'
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (automation-hub)'})
    try:
        raw = urllib.request.urlopen(request, timeout=20).read()
    except OSError as exc:
        sys.exit(f'Fetch failed: {exc}')
    with open(name, 'wb') as fh:
        fh.write(raw)
    print(f'Saved {len(raw) / 1024:.0f} KB -> {os.path.abspath(name)}')


if __name__ == '__main__':
    main()
