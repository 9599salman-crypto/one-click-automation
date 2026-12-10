#!/usr/bin/env python3
"""One-click: convert a .env file to JSON (values kept as strings)."""
import json
import sys
from pathlib import Path


def main():
    src = Path(input('.env file (Enter = .env): ').strip() or '.env')
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    data = {}
    for line in src.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, _, value = line.partition('=')
        data[key.strip()] = value.strip().strip('"').strip("'")
    out = Path('env.json')
    out.write_text(json.dumps(data, indent=2), encoding='utf-8')
    print(f'{len(data)} variables -> {out}')
    print('Note: env.json may contain secrets - do not commit it.')


if __name__ == '__main__':
    main()
