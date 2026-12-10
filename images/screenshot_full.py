#!/usr/bin/env python3
"""One-click: take a full-screen screenshot and save it with a timestamp."""
import sys
from datetime import datetime
from pathlib import Path

try:
    from PIL import ImageGrab
except ImportError:
    print('Needs Pillow:  pip install Pillow')
    sys.exit(1)


def main():
    out_dir = Path('screenshots')
    out_dir.mkdir(exist_ok=True)
    name = out_dir / f'screen_{datetime.now():%Y%m%d_%H%M%S}.png'
    image = ImageGrab.grab()
    image.save(name)
    print(f'Screenshot saved: {name.resolve()} ({image.size[0]}x{image.size[1]})')


if __name__ == '__main__':
    main()
