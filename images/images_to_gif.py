#!/usr/bin/env python3
"""One-click: turn numbered images in a folder into an animated GIF."""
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
    folder = Path(_ask('Folder with frames', '.'))
    ms = int(_ask('Delay per frame (ms)', '300'))
    exts = {'.jpg', '.jpeg', '.png'}
    frames = [Image.open(p).convert('RGB') for p in sorted(folder.iterdir())
              if p.suffix.lower() in exts]
    if len(frames) < 2:
        sys.exit('Need at least 2 images for a GIF.')
    out = folder / 'animation.gif'
    frames[0].save(out, 'GIF', save_all=True, append_images=frames[1:],
                   duration=ms, loop=0)
    print(f'{len(frames)} frames -> {out}')

if __name__ == '__main__':
    main()
