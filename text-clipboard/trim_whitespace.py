#!/usr/bin/env python3
"""One-click: clean a text file - trim line ends, drop empty lines, collapse spaces."""
import re
import sys
from pathlib import Path


def main():
    src = Path(input('File: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    lines = src.read_text(encoding='utf-8', errors='ignore').splitlines()
    mode = input('Mode - trim / noempty / collapse (Enter = trim): ').strip().lower() or 'trim'
    if mode.startswith('noe'):
        result = [line.strip() for line in lines if line.strip()]
    elif mode.startswith('col'):
        text = re.sub(r'[ \t]+', ' ', '\n'.join(lines)).strip()
        result = text.splitlines()
    else:
        result = [line.rstrip() for line in lines]
    out = src.with_name(src.stem + '_clean.txt')
    out.write_text('\n'.join(result) + '\n', encoding='utf-8')
    print(f'Cleaned -> {out}')


if __name__ == '__main__':
    main()
