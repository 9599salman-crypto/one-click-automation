#!/usr/bin/env python3
"""One-click: encode/decode Base64 for text or files."""
import base64
import sys
from pathlib import Path


def main():
    mode = input('encode / decode / file-encode / file-decode (Enter = encode): ').strip().lower() or 'encode'
    if mode.startswith('file-encode'):
        src = Path(input('File: ').strip().strip('"'))
        if not src.is_file():
            sys.exit('File not found.')
        out = src.with_name(src.name + '.b64.txt')
        out.write_text(base64.b64encode(src.read_bytes()).decode(), encoding='utf-8')
        print('Encoded ->', out)
    elif mode.startswith('file-decode'):
        src = Path(input('.b64 file: ').strip().strip('"'))
        if not src.is_file():
            sys.exit('File not found.')
        out = Path(src.name.replace('.b64.txt', '_decoded.bin'))
        out.write_bytes(base64.b64decode(src.read_text()))
        print('Decoded ->', out)
    else:
        text = input('Text: ')
        if mode.startswith('enc'):
            print(base64.b64encode(text.encode()).decode())
        else:
            try:
                print(base64.b64decode(text).decode('utf-8', errors='replace'))
            except Exception:
                print('Not valid Base64.')


if __name__ == '__main__':
    main()
