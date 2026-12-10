#!/usr/bin/env python3
"""One-click: extract a page range from a PDF (e.g. 3-7)."""
import sys
try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    print('Needs pypdf:  pip install pypdf')
    sys.exit(1)
from pathlib import Path




def _ask(prompt, default=None):
    line = f'{prompt}' + (f' (Enter = {default})' if default is not None else '') + ': '
    value = input(line).strip()
    return value or default


def main():
    src = Path(_ask('PDF file').strip('"'))
    reader = PdfReader(str(src))
    total = len(reader.pages)
    print('Total pages:', total)
    rule = _ask('Pages to keep (e.g. 3-7 or 1,4,9)')
    wanted = set()
    for part in rule.split(','):
        if '-' in part:
            a, b = part.split('-')
            wanted.update(range(int(a), int(b) + 1))
        elif part.strip().isdigit():
            wanted.add(int(part))
    wanted = sorted(n for n in wanted if 1 <= n <= total)
    if not wanted:
        sys.exit('No valid pages selected.')
    writer = PdfWriter()
    for n in wanted:
        writer.add_page(reader.pages[n - 1])
    out = src.with_name(src.stem + '_extract.pdf')
    with open(out, 'wb') as fh:
        writer.write(fh)
    print(f'{len(wanted)} pages -> {out}')

if __name__ == '__main__':
    main()
