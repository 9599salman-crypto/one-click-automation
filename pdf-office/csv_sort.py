#!/usr/bin/env python3
"""One-click: sort a CSV by any column (numeric or text, asc/desc)."""
import csv
import sys
from pathlib import Path


def main():
    src = Path(input('CSV file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    with open(src, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    if len(rows) < 2:
        print('CSV needs a header and at least one row.')
        return
    header, data = rows[0], rows[1:]
    print('Columns:', ', '.join(f'{i}: {h}' for i, h in enumerate(header)))
    index = input('Column number to sort by: ').strip()
    if not index.isdigit() or int(index) >= len(header):
        sys.exit('Invalid column number.')
    index = int(index)
    reverse = input('Descending? [y/N]: ').strip().lower().startswith('y')

    def key(row):
        value = row[index] if index < len(row) else ''
        try:
            return (0, float(value.replace(',', '')))
        except ValueError:
            return (1, value.lower())

    data.sort(key=key, reverse=reverse)
    out = src.with_name(src.stem + '_sorted.csv')
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        writer = csv.writer(fh)
        writer.writerow(header)
        writer.writerows(data)
    print(f'Sorted -> {out}')


if __name__ == '__main__':
    main()
