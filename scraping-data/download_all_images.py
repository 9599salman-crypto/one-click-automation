#!/usr/bin/env python3
"""One-click: download every image from a web page into a folder."""
import os
import sys
from urllib.parse import urljoin, urlparse
import urllib.request

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print('Needs requests + beautifulsoup4:')
    print('  pip install requests beautifulsoup4')
    sys.exit(1)


def main():
    url = input('Page URL: ').strip()
    if not url:
        sys.exit('No URL given.')
    try:
        page = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=20)
    except requests.RequestException as exc:
        sys.exit(f'Fetch failed: {exc}')
    soup = BeautifulSoup(page.text, 'html.parser')
    images = [urljoin(url, tag.get('src', '')) for tag in soup.find_all('img')]
    images = [image for image in images if urlparse(image).scheme in ('http', 'https')]
    if not images:
        print('No images found (page may load them with JavaScript).')
        return
    folder = Path = None  # placeholder removed below
    import pathlib
    folder = pathlib.Path('page_images')
    folder.mkdir(exist_ok=True)
    print(f'Downloading {len(images)} images...')
    ok = 0
    for index, image_url in enumerate(dict.fromkeys(images), 1):
        name = os.path.basename(urlparse(image_url).path) or f'img_{index}.jpg'
        try:
            data = urllib.request.urlopen(
                urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'}),
                timeout=15).read()
            (folder / name).write_bytes(data)
            ok += 1
            print(f'  [{ok}] {name[:50]} ({len(data) // 1024} KB)')
        except OSError:
            print(f'  skip {image_url[:60]}')
    print(f'{ok} images -> {folder.resolve()}')


if __name__ == '__main__':
    main()
