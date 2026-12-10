#!/usr/bin/env python3
"""One-click: read an RSS/Atom feed's latest titles (no extra libraries)."""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET


def main():
    url = input('RSS feed URL (Enter = BBC world): ').strip() or \
        'https://feeds.bbci.co.uk/news/world/rss.xml'
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        raw = urllib.request.urlopen(request, timeout=20).read()
    except OSError as exc:
        sys.exit(f'Feed fetch failed: {exc}')
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        sys.exit('Not a valid RSS/Atom feed.')
    items = root.iter('item')
    titles = []
    for item in items:
        title = (item.findtext('title') or '').strip()
        link = (item.findtext('link') or '').strip()
        pub = (item.findtext('pubDate') or '').strip()
        if title:
            titles.append((title, link, pub))
        if len(titles) >= 20:
            break
    if not titles:
        sys.exit('No <item> entries found (maybe an Atom feed - titles parsed empty).')
    print()
    for i, (title, link, pub) in enumerate(titles, 1):
        print(f'{i:>2}. {re.sub(r"<[^>]+>", "", title)[:90]}')
        if pub:
            print(f'    {pub}')
        if link:
            print(f'    {link[:90]}')


if __name__ == '__main__':
    main()
