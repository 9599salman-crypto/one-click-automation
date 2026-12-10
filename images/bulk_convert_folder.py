#!/usr/bin/env python3
"""One-click: convert every image in a folder to one format (into converted/ folder)."""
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
    target = _ask('Target format (png / jpg / webp)', 'webp').lower().lstrip('.')
    out_dir = folder / 'converted'
    out_dir.mkdir(exist_ok=True)
    exts = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp'}
    done = 0
    for src in sorted(folder.iterdir()):
        if src.suffix.lower() not in exts:
            continue
        img = Image.open(src)
        out = out_dir / (src.stem + '.' + target)
        if target in ('jpg', 'jpeg'):
            img.convert('RGB').save(out, 'JPEG', quality=90)
        else:
            img.save(out, target.upper())
        done += 1
    print(f'Converted {done} images -> {out_dir}')

if __name__ == '__main__':
    main()
