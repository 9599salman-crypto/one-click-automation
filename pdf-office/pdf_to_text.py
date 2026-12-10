#!/usr/bin/env python3
"""One-click: extract all text from a PDF into a .txt file."""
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
    chunks = []
    for i, page in enumerate(reader.pages, 1):
        chunks.append(f'--- page {i} ---\n' + (page.extract_text() or ''))
    out = src.with_suffix('.txt')
    out.write_text('\n\n'.join(chunks), encoding='utf-8')
    print(f'{len(reader.pages)} pages -> {out}')

if __name__ == '__main__':
    main()
