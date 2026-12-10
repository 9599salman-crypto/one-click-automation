#!/usr/bin/env python3
"""One-click: convert an image to black & white."""
import sys
try:
    from PIL import Image, ImageEnhance
except ImportError:
    print('Needs Pillow:  pip install Pillow')
    sys.exit(1)
from pathlib import Path




def _ask(prompt, default=None):
    line = f'{prompt}' + (f' (Enter = {default})' if default is not None else '') + ': '
    value = input(line).strip()
    return value or default


def main():
    src = Path(_ask('Image file').strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    out = src.with_name(src.stem + '_bw.jpg')
    Image.open(src).convert('L').save(out, 'JPEG', quality=90)
    print('Grayscale ->', out)

if __name__ == '__main__':
    main()
