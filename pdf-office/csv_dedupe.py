#!/usr/bin/env python3
"""One-click: remove duplicate rows from a CSV (keeps first occurrence)."""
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
    seen = set()
    unique = [rows[0]]
    dupes = 0
    for row in rows[1:]:
        key = tuple(row)
        if key in seen:
            dupes += 1
        else:
            seen.add(key)
            unique.append(row)
    out = src.with_name(src.stem + '_deduped.csv')
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh).writerows(unique)
    print(f'{len(rows) - 1} rows -> {len(unique) - 1} rows ({dupes} duplicates removed)')


if __name__ == '__main__':
    main()
