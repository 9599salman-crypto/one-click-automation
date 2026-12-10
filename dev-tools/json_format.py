#!/usr/bin/env python3
"""One-click: pretty-print or minify a JSON file."""
import json
import sys
from pathlib import Path


def main():
    src = Path(input('JSON file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    data = json.loads(src.read_text(encoding='utf-8'))
    mode = input('Mode - pretty / minify (Enter = pretty): ').strip().lower() or 'pretty'
    if mode.startswith('m'):
        out_text = json.dumps(data, separators=(',', ':'), ensure_ascii=False)
    else:
        out_text = json.dumps(data, indent=2, ensure_ascii=False)
    out = src.with_name(src.stem + ('.min.json' if mode.startswith('m') else '.pretty.json'))
    out.write_text(out_text, encoding='utf-8')
    print('Wrote', out)


if __name__ == '__main__':
    main()
