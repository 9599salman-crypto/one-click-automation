#!/usr/bin/env python3
"""One-click: convert YAML to JSON."""
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print('Needs PyYAML:  pip install PyYAML')
    sys.exit(1)


def main():
    src = Path(input('YAML file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    data = yaml.safe_load(src.read_text(encoding='utf-8'))
    out = src.with_suffix('.json')
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
    print('JSON ->', out)


if __name__ == '__main__':
    main()
