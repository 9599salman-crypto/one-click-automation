#!/usr/bin/env python3
"""One-click: compute MD5/SHA1/SHA256 checksums of a file (verify downloads)."""
import hashlib
import sys
from pathlib import Path


def main():
    src = Path(input('File: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    data = src.read_bytes()
    print(f'\n{src.name}  ({len(data) / (1024 * 1024):.1f} MB)')
    for name in ('md5', 'sha1', 'sha256'):
        digest = getattr(hashlib, name)(data).hexdigest()
        print(f'  {name:<7}: {digest}')
    expected = input('\nPaste expected SHA256 to verify (Enter = skip): ').strip().lower()
    if expected:
        actual = hashlib.sha256(data).hexdigest()
        print('MATCH - file is intact.' if actual == expected else 'MISMATCH - do not trust this file!')


if __name__ == '__main__':
    main()
