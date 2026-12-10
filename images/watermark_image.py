#!/usr/bin/env python3
"""One-click: stamp a text watermark on an image (bottom-right)."""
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
    from PIL import ImageDraw, ImageFont
    src = Path(_ask('Image file').strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    text = _ask('Watermark text', '(c) yourname')
    img = Image.open(src).convert('RGBA')
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    try:
        font = ImageFont.truetype('arial.ttf', max(18, img.width // 30))
    except Exception:
        font = ImageFont.load_default()
    box = draw.textbbox((0, 0), text, font=font)
    w, h = box[2] - box[0], box[3] - box[1]
    draw.text((img.width - w - 20, img.height - h - 20), text,
              font=font, fill=(255, 255, 255, 180))
    out = src.with_name(src.stem + '_watermarked.png')
    Image.alpha_composite(img, layer).convert('RGB').save(out)
    print('Watermarked ->', out)

if __name__ == '__main__':
    main()
