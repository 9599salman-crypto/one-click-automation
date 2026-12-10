#!/usr/bin/env python3
"""One-click: convert an Excel sheet to JSON (first row = keys)."""
import json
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
    sheet = book[book.sheetnames[0]]
    rows = list(sheet.iter_rows(values_only=True))
    if len(rows) < 2:
        print('Sheet needs a header row plus data.')
        return
    header = [str(h) if h is not None else f'col{i}' for i, h in enumerate(rows[0])]
    records = []
    for row in rows[1:]:
        record = {header[i]: row[i] for i in range(min(len(header), len(row)))}
        records.append(record)
    out = src.with_suffix('.json')
    out.write_text(json.dumps(records, indent=2, ensure_ascii=False, default=str),
                   encoding='utf-8')
    print(f'{len(records)} records -> {out}')


if __name__ == '__main__':
    main()
