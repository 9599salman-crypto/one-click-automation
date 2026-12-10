#!/usr/bin/env python3
"""One-click: rename photos to their capture date (IMG_20260108_142300.jpg)."""
import os
import sys

try:
    from PIL import Image
    from PIL.ExifTags import Base
except ImportError:
    print('Needs Pillow:  pip install Pillow')
    sys.exit(1)
from datetime import datetime


def main():
    folder = input('Photo folder (Enter = current): ').strip() or '.'
    exts = ('.jpg', '.jpeg', '.png', '.heic', '.webp')
    photos = [f for f in os.listdir(folder) if f.lower().endswith(exts)]
    if not photos:
        print('No photos found.')
        return
    plan = []
    for name in photos:
        path = os.path.join(folder, name)
        stamp = None
        try:
            exif = Image.open(path)._getexif() or {}
            raw = exif.get(36867) or exif.get(306)
            if raw:
                stamp = datetime.strptime(str(raw), '%Y:%m:%d %H:%M:%S')
        except Exception:
            stamp = None
        if stamp is None:
            stamp = datetime.fromtimestamp(os.path.getmtime(path))
        ext = os.path.splitext(name)[1].lower()
        plan.append((path, f'IMG_{stamp.strftime("%Y%m%d_%H%M%S")}{ext}'))
    if input(f'Rename {len(plan)} photos by date? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for path, new_name in plan:
        dst = os.path.join(folder, new_name)
        n = 1
        while os.path.exists(dst) and os.path.abspath(dst) != os.path.abspath(path):
            stem, ext = os.path.splitext(new_name)
            dst = os.path.join(folder, f'{stem}_{n}{ext}')
            n += 1
        os.rename(path, dst)
    print('Renamed. Files now sort by capture time.')


if __name__ == '__main__':
    main()
