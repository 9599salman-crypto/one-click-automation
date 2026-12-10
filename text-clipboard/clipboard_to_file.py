#!/usr/bin/env python3
"""One-click: paste the clipboard straight into a text file."""
import sys
from datetime import datetime
from pathlib import Path

try:
    import pyperclip
except ImportError:
    print('Needs pyperclip:  pip install pyperclip')
    sys.exit(1)


def main():
    text = pyperclip.paste()
    if not text.strip():
        print('Clipboard is empty.')
        return
    name = input('File name (Enter = clipboard_<time>.txt): ').strip()
    if not name:
        name = f'clipboard_{datetime.now():%Y%m%d_%H%M%S}.txt'
    out = Path(name).with_suffix('.txt')
    out.write_text(text, encoding='utf-8')
    print(f'Saved {len(text)} chars -> {out.resolve()}')


if __name__ == '__main__':
    main()
