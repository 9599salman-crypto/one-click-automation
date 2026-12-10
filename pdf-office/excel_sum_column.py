#!/usr/bin/env python3
"""One-click: quick totals of one numeric column in an Excel sheet."""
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
    print('Sheets:', ', '.join(book.sheetnames))
    sheet_name = input('Sheet (Enter = first): ').strip() or book.sheetnames[0]
    sheet = book[sheet_name]
    header = [cell.value for cell in next(sheet.iter_rows(max_row=1))]
    print('Columns:', ', '.join(str(h) for h in header))
    letter = input('Column letter (e.g. D): ').strip().upper()
    if not letter.isalpha() or len(letter) > 1:
        sys.exit('Use a single column letter like D.')
    index = ord(letter) - ord('A')
    total = count = 0.0
    for row in sheet.iter_rows(min_row=2, values_only=True):
        value = row[index] if index < len(row) else None
        if isinstance(value, (int, float)):
            total += value
            count += 1
    print(f'\nRows with numbers : {count}')
    print(f'Sum of column {letter}: {total:,.2f}')
    if count:
        print(f'Average           : {total / count:,.2f}')


if __name__ == '__main__':
    main()
