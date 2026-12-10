#!/usr/bin/env python3
"""One-click: merge several PDFs (sorted by name) into one file."""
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
    folder = Path(_ask('Folder with PDFs', '.'))
    pdfs = sorted(folder.glob('*.pdf'))
    if len(pdfs) < 2:
        sys.exit('Need at least 2 PDFs.')
    print('Merging in this order:')
    for i, pdf in enumerate(pdfs, 1):
        print(f'  {i}. {pdf.name}')
    writer = PdfWriter()
    for pdf in pdfs:
        writer.append(str(pdf))
    out = folder / 'merged.pdf'
    with open(out, 'wb') as fh:
        writer.write(fh)
    print(f'{len(pdfs)} PDFs -> {out}')

if __name__ == '__main__':
    main()
