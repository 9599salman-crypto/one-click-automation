#!/usr/bin/env python3
"""One-click: compare two text files with a unified diff."""
import difflib
import sys
from pathlib import Path


def main():
    a = Path(input('File A: ').strip().strip('"'))
    b = Path(input('File B: ').strip().strip('"'))
    if not (a.is_file() and b.is_file()):
        sys.exit('Both files must exist.')
    lines_a = a.read_text(encoding='utf-8', errors='ignore').splitlines()
    lines_b = b.read_text(encoding='utf-8', errors='ignore').splitlines()
    diff = difflib.unified_diff(lines_a, lines_b, fromfile=str(a), tofile=str(b), lineterm='')
    changes = list(diff)
    if not changes:
        print('Files are identical.')
        return
    print('\n'.join(changes[:200]))
    print(f'\n({len(changes)} diff lines total)')


if __name__ == '__main__':
    main()
