#!/usr/bin/env python3
"""One-click: show PDF details: page count, metadata, encryption."""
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
    print(f'File    : {src.name}')
    print(f'Pages   : {len(reader.pages)}')
    print(f'Encrypted: {reader.is_encrypted}')
    meta = reader.metadata or {}
    for key, value in meta.items():
        print(f'{str(key).lstrip("/"):<8}: {str(value)[:60]}')

if __name__ == '__main__':
    main()
