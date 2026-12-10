#!/usr/bin/env python3
"""One-click: split a big CSV into smaller files of N rows (header kept)."""
import csv
import sys
from pathlib import Path


def main():
    src = Path(input('CSV file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    size = input('Rows per file (Enter = 1000): ').strip()
    size = int(size) if size.isdigit() else 1000
    with open(src, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    if len(rows) <= 1:
        print('Nothing to split.')
        return
    header, data = rows[0], rows[1:]
    out_dir = src.parent / (src.stem + '_parts')
    out_dir.mkdir(exist_ok=True)
    for part, start in enumerate(range(0, len(data), size), 1):
        out = out_dir / f'{src.stem}_part{part:02d}.csv'
        with open(out, 'w', encoding='utf-8', newline='') as fh:
            writer = csv.writer(fh)
            writer.writerow(header)
            writer.writerows(data[start:start + size])
        print('  wrote', out.name)
    print(f'{len(data)} rows split into {(len(data) + size - 1) // size} files.')


if __name__ == '__main__':
    main()
