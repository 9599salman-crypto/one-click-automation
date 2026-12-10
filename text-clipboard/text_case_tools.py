#!/usr/bin/env python3
"""One-click: change case of clipboard text or a file (UPPER / lower / Title / Sentence)."""
import sys

try:
    import pyperclip
except ImportError:
    print('Needs pyperclip:  pip install pyperclip')
    sys.exit(1)


def to_sentence(text):
    return '. '.join(part.strip().capitalize() for part in text.split('.') if part.strip())


def main():
    source = input('Source - clipboard / file (Enter = clipboard): ').strip().lower() or 'clipboard'
    if source.startswith('f'):
        from pathlib import Path
        src = Path(input('File: ').strip().strip('"'))
        if not src.is_file():
            sys.exit('File not found.')
        text = src.read_text(encoding='utf-8', errors='ignore')
    else:
        text = pyperclip.paste()
    if not text:
        sys.exit('No text to convert.')
    mode = input('Mode - upper / lower / title / sentence (Enter = title): ').strip().lower() or 'title'
    result = {'upper': text.upper, 'lower': text.lower, 'title': text.title}.get(
        mode, to_sentence)(text) if mode not in ('upper', 'lower', 'title') else \
        {'upper': text.upper(), 'lower': text.lower(), 'title': text.title()}[mode]
    pyperclip.copy(result)
    print('\nConverted (copied back to clipboard):\n')
    print(result[:400])


if __name__ == '__main__':
    main()
