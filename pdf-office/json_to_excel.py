#!/usr/bin/env python3
"""One-click: convert a JSON file (list of objects) into an Excel sheet."""
import json
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
except ImportError:
    print('Needs openpyxl:  pip install openpyxl')
    sys.exit(1)


def main():
    src = Path(input('JSON file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    data = json.loads(src.read_text(encoding='utf-8'))
    if isinstance(data, dict):
        data = [data]
    if not isinstance(data, list) or not data:
        print('JSON must be a list of objects.')
        return
    keys = sorted({k for item in data if isinstance(item, dict) for k in item})
    book = Workbook()
    sheet = book.active
    sheet.title = 'data'
    sheet.append(keys)
    for item in data:
        sheet.append([item.get(k, '') for k in keys])
    out = src.with_suffix('.xlsx')
    book.save(out)
    print(f'{len(data)} rows -> {out}')


if __name__ == '__main__':
    main()
