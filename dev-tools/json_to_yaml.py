#!/usr/bin/env python3
"""One-click: convert JSON to YAML."""
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print('Needs PyYAML:  pip install PyYAML')
    sys.exit(1)


def main():
    src = Path(input('JSON file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    data = json.loads(src.read_text(encoding='utf-8'))
    out = src.with_suffix('.yaml')
    out.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True),
                   encoding='utf-8')
    print('YAML ->', out)


if __name__ == '__main__':
    main()
