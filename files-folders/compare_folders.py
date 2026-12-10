#!/usr/bin/env python3
"""One-click: compare two folders - missing files and size mismatches."""
import os


def listing(folder):
    out = {}
    for root, _dirs, names in os.walk(folder):
        for name in names:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder)
            try:
                out[rel] = os.path.getsize(full)
            except OSError:
                pass
    return out


def main():
    a = input('Folder A: ').strip()
    b = input('Folder B: ').strip()
    if not (os.path.isdir(a) and os.path.isdir(b)):
        print('Both folders must exist.')
        return
    la, lb = listing(a), listing(b)
    only_a = sorted(set(la) - set(lb))
    only_b = sorted(set(lb) - set(la))
    differ = sorted(k for k in set(la) & set(lb) if la[k] != lb[k])
    print(f'\nOnly in A ({len(only_a)}):')
    for rel in only_a[:20]:
        print('  ', rel)
    print(f'Only in B ({len(only_b)}):')
    for rel in only_b[:20]:
        print('  ', rel)
    print(f'Different size ({len(differ)}):')
    for rel in differ[:20]:
        print('  ', rel)


if __name__ == '__main__':
    main()
