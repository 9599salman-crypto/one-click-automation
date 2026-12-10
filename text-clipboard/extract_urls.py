#!/usr/bin/env python3
"""One-click: extract all http(s) links from a file (or pasted text)."""
import re
import sys
from pathlib import Path

PATTERN = re.compile(r'https?://[^\s<>"\')\]]+')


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
    urls = sorted(set(url.rstrip('.,;') for url in PATTERN.findall(text)))
    print(f'\n{len(urls)} unique URLs:')
    for url in urls[:60]:
        print('  ', url)
    if len(urls) > 60:
        print(f'  ... and {len(urls) - 60} more')
    if urls and input('\nSave to urls.txt? [Y/n]: ').strip().lower() != 'n':
        Path('urls.txt').write_text('\n'.join(urls) + '\n', encoding='utf-8')
        print('Saved.')


if __name__ == '__main__':
    main()
