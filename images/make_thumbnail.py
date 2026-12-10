#!/usr/bin/env python3
"""One-click: create a small thumbnail (max side 256px by default)."""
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
    max_side = int(_ask('Max side px', '256'))
    img = Image.open(src)
    img.thumbnail((max_side, max_side), Image.LANCZOS)
    out = src.with_name(src.stem + '_thumb.jpg')
    img.convert('RGB').save(out, 'JPEG', quality=85)
    print('Thumbnail ->', out, img.size)

if __name__ == '__main__':
    main()
