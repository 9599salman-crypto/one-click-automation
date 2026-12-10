#!/usr/bin/env python3
"""One-click: extract every frame of a GIF into PNG files."""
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
    src = Path(_ask('GIF file').strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    out_dir = src.parent / (src.stem + '_frames')
    out_dir.mkdir(exist_ok=True)
    with Image.open(src) as gif:
        count = 0
        for index in range(gif.n_frames):
            gif.seek(index)
            gif.convert('RGBA').save(out_dir / f'frame_{index:04d}.png')
            count += 1
    print(f'{count} frames -> {out_dir}')

if __name__ == '__main__':
    main()
