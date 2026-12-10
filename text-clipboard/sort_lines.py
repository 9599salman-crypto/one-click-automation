#!/usr/bin/env python3
"""One-click: sort the lines of a file (asc / desc / numeric / unique+sort)."""
import sys
from pathlib import Path


def main():
    src = Path(input('File: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    lines = src.read_text(encoding='utf-8', errors='ignore').splitlines()
    mode = input('Mode - asc / desc / numeric / unique (Enter = asc): ').strip().lower() or 'asc'
    if mode.startswith('d'):
        result = sorted(lines, reverse=True)
    elif mode.startswith('n'):
        result = sorted(lines, key=lambda line: (len(line), line))
    elif mode.startswith('u'):
        result = sorted(set(lines))
    else:
        result = sorted(lines)
    out = src.with_name(src.stem + '_sorted.txt')
    out.write_text('\n'.join(result) + '\n', encoding='utf-8')
    print(f'Sorted {len(lines)} lines -> {out}')


if __name__ == '__main__':
    main()
