#!/usr/bin/env python3
"""One-click: remove password protection from a PDF you can open (know the password)."""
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
    password = _ask('Current password')
    reader = PdfReader(str(src))
    if reader.is_encrypted:
        reader.decrypt(password)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    out = src.with_name(src.stem + '_unlocked.pdf')
    with open(out, 'wb') as fh:
        writer.write(fh)
    print('Unlocked ->', out)

if __name__ == '__main__':
    main()
