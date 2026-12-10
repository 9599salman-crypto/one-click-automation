#!/usr/bin/env python3
"""One-click: resize an image to a target width, keeping the aspect ratio."""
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
    width = int(_ask('Target width in px', '1280'))
    img = Image.open(src)
    ratio = width / img.width
    size = (width, max(1, round(img.height * ratio)))
    out = src.with_name(f'{src.stem}_{width}px{src.suffix}')
    img.resize(size, Image.LANCZOS).save(out)
    print(f'Resized {img.size} -> {size}; saved {out}')

if __name__ == '__main__':
    main()
