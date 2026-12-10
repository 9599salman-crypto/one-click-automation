#!/usr/bin/env python3
"""One-click: build a grid collage from images in a folder (first 9 by default)."""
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
    cols = int(_ask('Columns', '3'))
    cell = int(_ask('Cell size px', '400'))
    exts = {'.jpg', '.jpeg', '.png', '.webp'}
    sources = [p for p in sorted(folder.iterdir()) if p.suffix.lower() in exts][:cols * cols]
    if not sources:
        sys.exit('No images found.')
    rows = (len(sources) + cols - 1) // cols
    canvas = Image.new('RGB', (cols * cell, rows * cell), 'white')
    for index, src in enumerate(sources):
        img = Image.open(src).convert('RGB')
        img.thumbnail((cell, cell), Image.LANCZOS)
        x = (index % cols) * cell + (cell - img.width) // 2
        y = (index // cols) * cell + (cell - img.height) // 2
        canvas.paste(img, (x, y))
    out = folder / 'collage.jpg'
    canvas.save(out, 'JPEG', quality=90)
    print(f'Collage with {len(sources)} images -> {out}')

if __name__ == '__main__':
    main()
