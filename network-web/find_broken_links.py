#!/usr/bin/env python3
"""One-click: fetch a page and test whether its links are alive."""
import sys
from urllib.parse import urljoin, urlparse

try:
    import requests
except ImportError:
    print('Needs requests + beautifulsoup4:  pip install requests beautifulsoup4')
    sys.exit(1)
try:
    from bs4 import BeautifulSoup
except ImportError:
    print('Needs beautifulsoup4:  pip install beautifulsoup4')
    sys.exit(1)


def main():
    url = input('Page URL: ').strip()
    if not url:
        sys.exit('No URL given.')
    try:
        page = requests.get(url, timeout=15)
    except requests.RequestException as exc:
        sys.exit(f'Could not fetch page: {exc}')
    soup = BeautifulSoup(page.text, 'html.parser')
    links = []
    for tag in soup.find_all('a', href=True):
        target = urljoin(url, tag['href'])
        if urlparse(target).scheme in ('http', 'https'):
            links.append(target)
    links = list(dict.fromkeys(links))[:60]
    print(f'Testing {len(links)} links...\n')
    broken = 0
    for link in links:
        try:
            result = requests.head(link, timeout=8, allow_redirects=True)
            if result.status_code >= 400:
                result = requests.get(link, timeout=10)
        except requests.RequestException:
            result = None
        ok = result is not None and result.status_code < 400
        if not ok:
            broken += 1
        code = result.status_code if result is not None else 'ERR'
        print(f'  [{code}] {link}')
    print(f'\n{broken} broken of {len(links)} links checked.')


if __name__ == '__main__':
    main()
