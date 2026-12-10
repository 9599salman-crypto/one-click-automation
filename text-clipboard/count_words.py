#!/usr/bin/env python3
"""One-click: word/character/line count for text (file or clipboard)."""
import sys

try:
    import pyperclip
except ImportError:
    pyperclip = None


def main():
    source = input('Source - file / clipboard / paste (Enter = paste): ').strip().lower() or 'paste'
    if source.startswith('f'):
        from pathlib import Path
        src = Path(input('File: ').strip().strip('"'))
        if not src.is_file():
            sys.exit('File not found.')
        text = src.read_text(encoding='utf-8', errors='ignore')
    elif source.startswith('c') and pyperclip:
        text = pyperclip.paste()
    else:
        print('Paste text, end with empty line:')
        text = '\n'.join(iter(input, ''))
    words = text.split()
    print(f'\nCharacters: {len(text)}')
    print(f'Words     : {len(words)}')
    print(f'Lines     : {len(text.splitlines())}')
    print(f'Paragraphs: {len([p for p in text.split("\n\n") if p.strip()])}')


if __name__ == '__main__':
    main()
