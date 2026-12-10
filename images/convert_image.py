#!/usr/bin/env python3
"""One-click: convert an image between jpg / png / webp."""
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
    target = _ask('Target format (png / jpg / webp)', 'webp').lower().lstrip('.')
    img = Image.open(src)
    out = src.with_suffix('.' + target)
    if target in ('jpg', 'jpeg'):
        img.convert('RGB').save(out, 'JPEG', quality=90)
    else:
        img.save(out, target.upper())
    print('Converted ->', out)

if __name__ == '__main__':
    main()
