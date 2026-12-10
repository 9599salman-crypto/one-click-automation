#!/usr/bin/env python3
"""One-click: split a PDF into one file per page (page_001.pdf, page_002.pdf ...)."""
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
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    reader = PdfReader(str(src))
    out_dir = src.parent / (src.stem + '_pages')
    out_dir.mkdir(exist_ok=True)
    for i, page in enumerate(reader.pages, 1):
        writer = PdfWriter()
        writer.add_page(page)
        with open(out_dir / f'page_{i:03d}.pdf', 'wb') as fh:
            writer.write(fh)
    print(f'{len(reader.pages)} pages -> {out_dir}')

if __name__ == '__main__':
    main()
