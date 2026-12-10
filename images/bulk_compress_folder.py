#!/usr/bin/env python3
"""One-click: compress every JPEG in a folder into compressed/ with a chosen quality."""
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
    folder = Path(_ask('Folder', '.'))
    quality = int(_ask('Quality 1-95', '75'))
    out_dir = folder / 'compressed'
    out_dir.mkdir(exist_ok=True)
    before_total = after_total = done = 0
    for src in sorted(folder.iterdir()):
        if src.suffix.lower() not in ('.jpg', '.jpeg'):
            continue
        img = Image.open(src).convert('RGB')
        out = out_dir / src.name
        img.save(out, 'JPEG', quality=quality, optimize=True)
        before_total += src.stat().st_size
        after_total += out.stat().st_size
        done += 1
    if done:
        print(f'{done} images: {before_total/1048576:.1f} MB -> {after_total/1048576:.1f} MB')
    else:
        print('No JPEGs found.')

if __name__ == '__main__':
    main()
