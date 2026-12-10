#!/usr/bin/env python3
"""One-click: quick stats for a CSV file (rows, columns, numeric summaries)."""
import csv
import sys
from pathlib import Path


def main():
    src = Path(input('CSV file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    with open(src, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    if not rows:
        print('Empty CSV.')
        return
    header, data = rows[0], rows[1:]
    print(f'\nFile : {src.name}')
    print(f'Rows : {len(data)}  Columns: {len(header)}')
    for i, name in enumerate(header):
        values = []
        for row in data:
            if i < len(row):
                try:
                    values.append(float(row[i].replace(',', '')))
                except ValueError:
                    pass
        if len(values) >= max(1, len(data) // 2):
            total = sum(values)
            print(f'  {name:<20} numbers={len(values)}  sum={total:,.2f}  '
                  f'avg={total / len(values):,.2f}  min={min(values):,.2f}  max={max(values):,.2f}')


if __name__ == '__main__':
    main()
