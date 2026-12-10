#!/usr/bin/env python3
"""One-click: extract all text from a Word .docx file."""
import sys
from pathlib import Path

try:
    import docx
except ImportError:
    print('Needs python-docx:  pip install python-docx')
    sys.exit(1)


def main():
    src = Path(input('Word file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    document = docx.Document(str(src))
    parts = [p.text for p in document.paragraphs if p.text.strip()]
    for table in document.tables:
        for row in table.rows:
            parts.append(' | '.join(cell.text.strip() for cell in row.cells))
    text = '\n'.join(parts)
    out = src.with_suffix('.txt')
    out.write_text(text, encoding='utf-8')
    print(f'{len(parts)} blocks -> {out}')
    print('\nPreview:')
    for line in parts[:10]:
        print(' ', line[:80])


if __name__ == '__main__':
    main()
