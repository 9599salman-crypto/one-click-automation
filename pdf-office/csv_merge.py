#!/usr/bin/env python3
"""One-click: merge all CSV files in a folder (same header) into one."""
import csv
import sys
from pathlib import Path


def main():
    folder = Path(input('Folder with CSVs (Enter = .): ').strip() or '.')
    csvs = sorted(folder.glob('*.csv'))
    if len(csvs) < 2:
        print('Need at least 2 CSVs.')
        sys.exit(1)
    out = folder / 'merged.csv'
    header = None
    total = 0
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        writer = csv.writer(fh)
        for src in csvs:
            with open(src, encoding='utf-8-sig', newline='') as src_fh:
                rows = list(csv.reader(src_fh))
            if not rows:
                continue
            if header is None:
                header = rows[0]
                writer.writerow(header)
            for row in rows[1:]:
                writer.writerow(row)
                total += 1
            print(f'  {src.name}: {len(rows) - 1} rows')
    print(f'{total} rows total -> {out}')


if __name__ == '__main__':
    main()
