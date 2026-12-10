#!/usr/bin/env python3
"""One-click: combine every image in a folder into one PDF (sorted by name)."""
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
    folder = Path(_ask('Folder with images', '.'))
    exts = {'.jpg', '.jpeg', '.png', '.webp'}
    pages = []
    for src in sorted(folder.iterdir()):
        if src.suffix.lower() in exts:
            pages.append(Image.open(src).convert('RGB'))
    if not pages:
        sys.exit('No images found in ' + str(folder))
    out = folder / 'images.pdf'
    pages[0].save(out, 'PDF', save_all=True, append_images=pages[1:])
    print(f'{len(pages)} pages -> {out}')

if __name__ == '__main__':
    main()
