#!/usr/bin/env python3
"""One-click: brighten or darken an image (factor below 1 darkens)."""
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
    factor = float(_ask('Factor (0.5 dark - 1.5 bright)', '1.3'))
    img = Image.open(src).convert('RGB')
    out = src.with_name(src.stem + '_bright.jpg')
    ImageEnhance.Brightness(img).enhance(factor).save(out, 'JPEG', quality=92)
    print('Saved ->', out)

if __name__ == '__main__':
    main()
