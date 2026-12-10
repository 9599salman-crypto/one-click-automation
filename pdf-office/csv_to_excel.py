#!/usr/bin/env python3
"""One-click: combine all CSV files in a folder into one Excel workbook."""
import csv
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
except ImportError:
    print('Needs openpyxl:  pip install openpyxl')
    sys.exit(1)


def main():
    folder = Path(input('Folder with CSVs (Enter = .): ').strip() or '.')
    csvs = sorted(folder.glob('*.csv'))
    if not csvs:
        print('No CSV files found.')
        sys.exit(1)
    book = Workbook()
    book.remove(book.active)
    for src in csvs:
        sheet = book.create_sheet(src.stem[:30])
        with open(src, encoding='utf-8-sig', newline='') as fh:
            for row in csv.reader(fh):
                sheet.append(row)
        print('  added', src.name)
    out = folder / 'combined.xlsx'
    book.save(out)
    print(f'{len(csvs)} CSVs -> {out}')


if __name__ == '__main__':
    main()
