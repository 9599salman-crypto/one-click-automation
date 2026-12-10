#!/usr/bin/env python3
"""One-click: copy a text file's content to the clipboard."""
import sys
from pathlib import Path

try:
    import pyperclip
except ImportError:
    print('Needs pyperclip:  pip install pyperclip')
    sys.exit(1)


def main():
    src = Path(input('File: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    text = src.read_text(encoding='utf-8', errors='ignore')
    pyperclip.copy(text)
    print(f'Copied {len(text)} characters to the clipboard.')


if __name__ == '__main__':
    main()
