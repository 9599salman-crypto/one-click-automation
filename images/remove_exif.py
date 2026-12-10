#!/usr/bin/env python3
"""One-click: strip EXIF/GPS metadata from a photo (privacy) - saves a clean copy."""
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
    src = Path(_ask('Photo file').strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    img = Image.open(src)
    clean = Image.new(img.mode, img.size)
    clean.putdata(list(img.getdata()))
    out = src.with_name(src.stem + '_clean.jpg')
    clean.convert('RGB').save(out, 'JPEG', quality=92)
    print('Clean copy (no EXIF) ->', out)

if __name__ == '__main__':
    main()
