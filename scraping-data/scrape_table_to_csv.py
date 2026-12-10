#!/usr/bin/env python3
"""One-click: save the first HTML table of a page as CSV."""
import csv
import sys
from pathlib import Path

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print('Needs requests + beautifulsoup4:')
    print('  pip install requests beautifulsoup4')
    sys.exit(1)


def main():
    url = input('Page URL with a table: ').strip()
    if not url:
        sys.exit('No URL given.')
    try:
        page = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=20)
    except requests.RequestException as exc:
        sys.exit(f'Fetch failed: {exc}')
    soup = BeautifulSoup(page.text, 'html.parser')
    table = soup.find('table')
    if table is None:
        sys.exit('No table found on that page.')
    rows = []
    for tr in table.find_all('tr'):
        cells = [cell.get_text(strip=True) for cell in tr.find_all(['th', 'td'])]
        if cells:
            rows.append(cells)
    out = Path('table_data.csv')
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh).writerows(rows)
    print(f'{len(rows)} rows -> {out.resolve()}')


if __name__ == '__main__':
    main()
