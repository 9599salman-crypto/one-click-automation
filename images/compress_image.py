#!/usr/bin/env python3
"""One-click: compress a JPEG/PNG image and show the size saved."""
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
        print('File not found:', src)
        sys.exit(1)
    quality = int(_ask('JPEG quality 1-95', '80'))
    out = src.with_name(src.stem + '_compressed.jpg')
    img = Image.open(src).convert('RGB')
    img.save(out, 'JPEG', quality=quality, optimize=True)
    before, after = src.stat().st_size, out.stat().st_size
    print(f'{before/1024:.0f} KB -> {after/1024:.0f} KB  ({100 - after * 100 // max(before, 1)}% smaller)')
    print('Saved:', out)

if __name__ == '__main__':
    main()
