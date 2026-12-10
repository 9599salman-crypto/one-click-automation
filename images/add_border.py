#!/usr/bin/env python3
"""One-click: add a solid border around an image."""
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
    width = int(_ask('Border width px', '20'))
    color = _ask('Color name (white/black)', 'white')
    img = Image.open(src)
    out = src.with_name(src.stem + '_border.png')
    Image.open(src).convert('RGB').save(out)
    from PIL import ImageOps
    ImageOps.expand(Image.open(src).convert('RGB'), border=width,
                    fill=color).save(out)
    print('Bordered ->', out)

if __name__ == '__main__':
    main()
