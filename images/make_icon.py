#!/usr/bin/env python3
"""One-click: turn a square image into a multi-size .ico icon (favicon ready)."""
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
    src = Path(_ask('Image file (square works best)').strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    img = Image.open(src)
    side = min(img.size)
    left, top = (img.width - side) // 2, (img.height - side) // 2
    square = img.crop((left, top, left + side, top + side))
    out = src.with_suffix('.ico')
    square.save(out, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print('Icon ->', out)

if __name__ == '__main__':
    main()
