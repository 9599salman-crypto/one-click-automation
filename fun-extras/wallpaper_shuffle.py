#!/usr/bin/env python3
"""One-click: set a random image from a folder as your Windows wallpaper."""
import ctypes
import os
import random
import sys
from pathlib import Path


def main():
    folder = Path(input('Folder with images (Enter = Pictures): ').strip() or
                  os.path.join(os.path.expanduser('~'), 'Pictures'))
    exts = {'.jpg', '.jpeg', '.png', '.bmp'}
    images = [p for p in folder.rglob('*') if p.suffix.lower() in exts]
    if not images:
        sys.exit('No images found in ' + str(folder))
    chosen = random.choice(images)
    SPI_SETDESKWALLPAPER = 20
    result = ctypes.windll.user32.SystemParametersInfoW(
        SPI_SETDESKWALLPAPER, 0, str(chosen.resolve()), 3)
    if result:
        print('Wallpaper set to:', chosen.name)
    else:
        print('Failed to set wallpaper (Windows-only, try again).')


if __name__ == '__main__':
    main()
