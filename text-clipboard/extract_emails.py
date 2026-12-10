#!/usr/bin/env python3
"""One-click: extract all email addresses from a file (or pasted text)."""
import re
import sys
from pathlib import Path

PATTERN = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')


def main():
    source = input('Source - file / paste (Enter = file): ').strip().lower() or 'file'
    if source.startswith('p'):
        print('Paste text, end with empty line:')
        text = '\n'.join(iter(input, ''))
    else:
        src = Path(input('File: ').strip().strip('"'))
        if not src.is_file():
            sys.exit('File not found.')
        text = src.read_text(encoding='utf-8', errors='ignore')
    emails = sorted(set(PATTERN.findall(text)))
    print(f'\n{len(emails)} unique emails:')
    for email in emails:
        print('  ', email)
    if emails and input('\nSave to emails.txt? [Y/n]: ').strip().lower() != 'n':
        Path('emails.txt').write_text('\n'.join(emails) + '\n', encoding='utf-8')
        print('Saved.')


if __name__ == '__main__':
    main()
