#!/usr/bin/env python3
"""One-click: overwrite a file with random data several times, then delete.

Note: on SSDs with wear leveling this reduces recoverability but is not
a guarantee. For absolute security use full-disk encryption.
"""
import os
import secrets
import sys
from pathlib import Path


def main():
    src = Path(input('File to shred: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    size = src.stat().st_size
    passes = input('Overwrite passes (Enter = 3): ').strip()
    passes = int(passes) if passes.isdigit() and passes > 0 else 3
    confirm = input(f'Shred {src.name} ({size} bytes, {passes} passes)? Type YES: ').strip().upper()
    if confirm != 'YES':
        print('Cancelled.')
        return
    with open(src, 'r+b') as fh:
        for pass_number in range(passes):
            fh.seek(0)
            remaining = size
            while remaining > 0:
                chunk = secrets.token_bytes(min(65536, remaining))
                fh.write(chunk)
                remaining -= len(chunk)
            fh.flush()
            os.fsync(fh.fileno())
            print(f'  pass {pass_number + 1}/{passes} done')
    src.unlink()
    print('File overwritten and deleted.')


if __name__ == '__main__':
    main()
