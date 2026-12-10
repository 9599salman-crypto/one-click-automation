#!/usr/bin/env python3
"""One-click: rotate an image by 90 / 180 / 270 degrees."""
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
    degrees = int(_ask('Rotate degrees (90/180/270)', '90'))
    img = Image.open(src).rotate(-degrees, expand=True)
    out = src.with_name(f'{src.stem}_rot{degrees}.jpg')
    img.save(out, 'JPEG', quality=92)
    print('Rotated ->', out)

if __name__ == '__main__':
    main()
