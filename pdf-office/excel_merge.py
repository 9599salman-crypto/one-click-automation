#!/usr/bin/env python3
"""One-click: merge all sheets of every Excel file in a folder into one workbook."""
import sys
from pathlib import Path

try:
    from openpyxl import Workbook, load_workbook
except ImportError:
    print('Needs openpyxl:  pip install openpyxl')
    sys.exit(1)


def main():
    folder = Path(input('Folder with .xlsx files (Enter = .): ').strip() or '.')
    files = sorted(folder.glob('*.xlsx'))
    files = [f for f in files if not f.name.startswith('~$')]
    if len(files) < 1:
        print('No xlsx files found.')
        sys.exit(1)
    merged = Workbook()
    merged.remove(merged.active)
    used_names = set()
    for src in files:
        book = load_workbook(src, read_only=True, data_only=True)
        for sheet in book.sheetnames:
            base = f'{src.stem[:20]}_{sheet[:15]}'
            name = base
            n = 1
            while name in used_names:
                name = f'{base}_{n}'
                n += 1
            used_names.add(name)
            target = merged.create_sheet(name)
            for row in book[sheet].iter_rows(values_only=True):
                target.append(row)
        book.close()
        print(f'  merged {src.name}')
    out = folder / 'merged.xlsx'
    merged.save(out)
    print(f'-> {out} ({len(used_names)} sheets)')


if __name__ == '__main__':
    main()
