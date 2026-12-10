#!/usr/bin/env python3
"""One-click: resize every image in a folder to a max width (copies to resized/ folder)."""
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
    width = int(_ask('Max width px', '1280'))
    out_dir = folder / 'resized'
    out_dir.mkdir(exist_ok=True)
    exts = {'.jpg', '.jpeg', '.png', '.webp'}
    done = 0
    for src in sorted(folder.iterdir()):
        if src.suffix.lower() not in exts:
            continue
        img = Image.open(src)
        if img.width > width:
            ratio = width / img.width
            img = img.resize((width, max(1, round(img.height * ratio))), Image.LANCZOS)
        img.save(out_dir / src.name)
        done += 1
    print(f'Resized {done} images -> {out_dir}')

if __name__ == '__main__':
    main()
