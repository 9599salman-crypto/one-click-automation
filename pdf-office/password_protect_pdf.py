#!/usr/bin/env python3
"""One-click: add password protection to a PDF."""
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
    password = _ask('Password')
    if not password:
        sys.exit('No password given.')
    reader = PdfReader(str(src))
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.encrypt(password)
    out = src.with_name(src.stem + '_locked.pdf')
    with open(out, 'wb') as fh:
        writer.write(fh)
    print('Protected ->', out)

if __name__ == '__main__':
    main()
