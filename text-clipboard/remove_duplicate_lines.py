#!/usr/bin/env python3
"""One-click: remove duplicate lines from a file (keeps first occurrence)."""
import sys
from pathlib import Path


def main():
    src = Path(input('File: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    lines = src.read_text(encoding='utf-8', errors='ignore').splitlines()
    seen = set()
    unique = []
    for line in lines:
        if line.strip() and line in seen:
            continue
        seen.add(line)
        unique.append(line)
    out = src.with_name(src.stem + '_unique.txt')
    out.write_text('\n'.join(unique) + '\n', encoding='utf-8')
    print(f'{len(lines)} lines -> {len(unique)} lines -> {out}')


if __name__ == '__main__':
    main()
