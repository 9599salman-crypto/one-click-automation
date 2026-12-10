#!/usr/bin/env python3
"""One-click: extract phone numbers from text (international + common formats)."""
import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r'(?:\+\d{1,3}[\s-]?)?(?:\(\d{2,4}\)|\d{2,5})[\s-]?\d{3,4}[\s-]?\d{3,4}')


def main():
    source = input('Source - file / paste (Enter = paste): ').strip().lower() or 'paste'
    if source.startswith('f'):
        src = Path(input('File: ').strip().strip('"'))
        if not src.is_file():
            sys.exit('File not found.')
        text = src.read_text(encoding='utf-8', errors='ignore')
    else:
        print('Paste text, end with empty line:')
        text = '\n'.join(iter(input, ''))
    found = sorted(set(m.strip() for m in PATTERN.findall(text)))
    print(f'\n{len(found)} candidates (check them - formats vary):')
    for number in found:
        print('  ', number)


if __name__ == '__main__':
    main()
