#!/usr/bin/env python3
"""One-click: save the current clipboard content into a timestamped file."""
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
    folder = Path('clipboard_notes')
    folder.mkdir(exist_ok=True)
    out = folder / f'{datetime.now():%Y%m%d_%H%M%S}.txt'
    out.write_text(text, encoding='utf-8')
    print(f'Saved {len(text)} characters -> {out.resolve()}')


if __name__ == '__main__':
    main()
