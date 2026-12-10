#!/usr/bin/env python3
"""One-click: strip a saved HTML page down to readable plain text."""
import html as html_module
import re
import sys
from pathlib import Path


def main():
    src = Path(input('HTML file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    raw = src.read_text(encoding='utf-8', errors='ignore')
    raw = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S | re.I)
    raw = re.sub(r'<br\s*/?>', '\n', raw, flags=re.I)
    raw = re.sub(r'</(p|div|li|h[1-6]|tr)>', '\n', raw, flags=re.I)
    raw = re.sub(r'<[^>]+>', ' ', raw)
    raw = html_module.unescape(raw)
    lines = [re.sub(r'\s+', ' ', line).strip() for line in raw.splitlines()]
    lines = [line for line in lines if line]
    out = src.with_suffix('.txt')
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'{len(lines)} text lines -> {out}')


if __name__ == '__main__':
    main()
