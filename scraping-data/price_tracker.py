#!/usr/bin/env python3
"""One-click: track a price/number on a page over time (logs to price_log.csv).

Set the URL and a REGEX below (or enter them when asked). Runs forever until
Ctrl+C, checking every N minutes and logging every change.
"""
import re
import sys
import time
import csv
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print('Needs requests:  pip install requests')
    sys.exit(1)


def main():
    url = input('Page URL: ').strip()
    pattern = input('Regex for the number (Enter = first price-like match): ').strip()
    if not pattern:
        pattern = r'(?<![\d.])(\d{1,6}(?:[.,]\d{2})?)\s*(?:€|\$|USD|INR|Rs\.?)'
    interval = input('Check every minutes (Enter = 30): ').strip()
    interval = int(interval) if interval.isdigit() else 30
    log = Path('price_log.csv')
    if not log.exists():
        with open(log, 'w', encoding='utf-8', newline='') as fh:
            csv.writer(fh).writerow(['time', 'value'])
    print(f'Watching {url} every {interval} min (Ctrl+C to stop)')
    last = None
    while True:
        try:
            page = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=20)
            match = re.search(pattern, page.text)
            value = match.group(1) if match else 'not found'
        except requests.RequestException as exc:
            value = f'error: {exc.__class__.__name__}'
        if value != last:
            stamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            print(f'  {stamp}  {value}')
            with open(log, 'a', encoding='utf-8', newline='') as fh:
                csv.writer(fh).writerow([stamp, value])
            last = value
        try:
            time.sleep(interval * 60)
        except KeyboardInterrupt:
            print('\nTracker stopped. Log:', log.resolve())
            return


if __name__ == '__main__':
    main()
