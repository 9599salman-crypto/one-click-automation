#!/usr/bin/env python3
"""One-click: make a QR code PNG for any URL or text."""
import sys
from pathlib import Path

try:
    import qrcode
except ImportError:
    print('Needs qrcode:  pip install qrcode')
    sys.exit(1)


def main():
    text = input('URL or text: ').strip()
    if not text:
        sys.exit('Nothing to encode.')
    name = input('Output name (Enter = qr.png): ').strip() or 'qr.png'
    out = Path(name).with_suffix('.png')
    image = qrcode.make(text)
    image.save(out)
    print(f'QR saved -> {out.resolve()}')


if __name__ == '__main__':
    main()
