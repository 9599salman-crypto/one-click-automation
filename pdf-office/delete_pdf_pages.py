#!/usr/bin/env python3
"""One-click: delete pages from a PDF (keep everything else)."""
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
    rule = _ask('Pages to DELETE (e.g. 2,5-6)')
    drop = set()
    for part in rule.split(','):
        if '-' in part:
            a, b = part.split('-')
            drop.update(range(int(a), int(b) + 1))
        elif part.strip().isdigit():
            drop.add(int(part))
    writer = PdfWriter()
    for n in range(1, total + 1):
        if n not in drop:
            writer.add_page(reader.pages[n - 1])
    out = src.with_name(src.stem + '_trimmed.pdf')
    with open(out, 'wb') as fh:
        writer.write(fh)
    print(f'Kept {len(writer.pages)} pages -> {out}')

if __name__ == '__main__':
    main()
