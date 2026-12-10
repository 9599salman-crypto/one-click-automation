#!/usr/bin/env python3
"""One-click: export every sheet of an Excel file to its own CSV."""
import csv
import sys
from pathlib import Path

try:
    from openpyxl import load_workbook
except ImportError:
    print('Needs openpyxl:  pip install openpyxl')
    sys.exit(1)


def main():
    src = Path(input('Excel file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    book = load_workbook(src, read_only=True, data_only=True)
    out_dir = src.parent / (src.stem + '_csv')
    out_dir.mkdir(exist_ok=True)
    for sheet in book.sheetnames:
        out = out_dir / f'{sheet}.csv'
        with open(out, 'w', encoding='utf-8-sig', newline='') as fh:
            writer = csv.writer(fh)
            for row in book[sheet].iter_rows(values_only=True):
                writer.writerow(['' if v is None else v for v in row])
        print('  wrote', out.name)
    print('CSV folder:', out_dir)


if __name__ == '__main__':
    main()
