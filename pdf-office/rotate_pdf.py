#!/usr/bin/env python3
"""One-click: rotate every page of a PDF by 90/180/270 degrees."""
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
    degrees = int(_ask('Rotate degrees (90/180/270)', '90'))
    reader = PdfReader(str(src))
    writer = PdfWriter()
    for page in reader.pages:
        page.rotate(degrees)
        writer.add_page(page)
    out = src.with_name(src.stem + '_rotated.pdf')
    with open(out, 'wb') as fh:
        writer.write(fh)
    print('Rotated ->', out)

if __name__ == '__main__':
    main()
