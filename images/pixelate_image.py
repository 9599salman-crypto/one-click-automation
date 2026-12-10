#!/usr/bin/env python3
"""One-click: pixelate an image (mosaic effect, no extra libraries)."""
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
    blocks = int(_ask('Pixel block size', '16'))
    img = Image.open(src).convert('RGB')
    small = img.resize((max(1, img.width // blocks), max(1, img.height // blocks)), Image.NEAREST)
    out = src.with_name(src.stem + '_pixel.jpg')
    small.resize(img.size, Image.NEAREST).save(out, 'JPEG', quality=90)
    print('Pixelated ->', out)

if __name__ == '__main__':
    main()
