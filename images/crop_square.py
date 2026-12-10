#!/usr/bin/env python3
"""One-click: crop an image to a centered square (ready for profile pictures)."""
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
    img = Image.open(src)
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    out = src.with_name(src.stem + '_square.jpg')
    img.crop((left, top, left + side, top + side)).save(out, 'JPEG', quality=92)
    print(f'Square {side}x{side} -> {out}')

if __name__ == '__main__':
    main()
