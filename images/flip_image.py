#!/usr/bin/env python3
"""One-click: mirror an image horizontally or vertically."""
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
    direction = _ask('Flip direction (h/v)', 'h').lower()
    img = Image.open(src)
    from PIL import ImageOps
    result = ImageOps.mirror(img) if direction.startswith('h') else ImageOps.flip(img)
    out = src.with_name(src.stem + '_flip.jpg')
    result.save(out, 'JPEG', quality=92)
    print('Flipped ->', out)

if __name__ == '__main__':
    main()
