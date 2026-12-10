#!/usr/bin/env python3
"""One-click: show EXIF metadata of a photo (camera, date, GPS if present)."""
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
    from PIL.ExifTags import TAGS
    src = Path(_ask('Photo file').strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    exif = Image.open(src)._getexif() or {}
    if not exif:
        print('No EXIF data (stripped or not a camera photo).')
        return
    for tag_id, value in exif.items():
        name = TAGS.get(tag_id, tag_id)
        text = str(value)
        print(f'  {name:<22} {text[:60]}')

if __name__ == '__main__':
    main()
