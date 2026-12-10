#!/usr/bin/env python3
"""One-click: screenshot after a 5-second countdown (capture menus/popups)."""
import sys
import time
from datetime import datetime
from pathlib import Path

try:
    from PIL import ImageGrab
except ImportError:
    print('Needs Pillow:  pip install Pillow')
    sys.exit(1)


def main():
    seconds = input('Countdown seconds (Enter = 5): ').strip()
    seconds = int(seconds) if seconds.isdigit() else 5
    print('Switch to the window you want to capture...')
    for left in range(seconds, 0, -1):
        print(f'  {left}...', flush=True)
        time.sleep(1)
    out_dir = Path('screenshots')
    out_dir.mkdir(exist_ok=True)
    name = out_dir / f'screen_{datetime.now():%Y%m%d_%H%M%S}.png'
    ImageGrab.grab().save(name)
    print('Saved:', name.resolve())


if __name__ == '__main__':
    main()
