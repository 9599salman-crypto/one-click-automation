#!/usr/bin/env python3
"""One-click: extract slide text from a PowerPoint file."""
import sys
from pathlib import Path

try:
    from pptx import Presentation
except ImportError:
    print('Needs python-pptx:  pip install python-pptx')
    sys.exit(1)


def main():
    src = Path(input('PowerPoint file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    deck = Presentation(str(src))
    lines = []
    for i, slide in enumerate(deck.slides, 1):
        lines.append(f'--- slide {i} ---')
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    text = ''.join(run.text for run in para.runs).strip()
                    if text:
                        lines.append(text)
    out = src.with_suffix('.txt')
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'{len(deck.slides.__iter__.__self__._sldIdLst) if False else len(list(deck.slides))} slides -> {out}')


if __name__ == '__main__':
    main()
