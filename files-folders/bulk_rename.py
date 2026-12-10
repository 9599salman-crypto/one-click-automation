#!/usr/bin/env python3
"""One-click: rename many files at once with a prefix + counter."""
import os


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    ext = input('Only files ending with (Enter = all): ').strip().lower()
    prefix = input('New name prefix: ').strip() or 'file'
    files = [f for f in sorted(os.listdir(folder))
             if os.path.isfile(os.path.join(folder, f))
             and not f.startswith('.')
             and (not ext or f.lower().endswith(ext))]
    if not files:
        print('No matching files.')
        return
    print(f'{len(files)} files will become {prefix}_1{ext or ""} ... {prefix}_{len(files)}{ext or ""}')
    if input('Proceed? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for i, name in enumerate(files, 1):
        src = os.path.join(folder, name)
        dst = os.path.join(folder, f'{prefix}_{i}{os.path.splitext(name)[1]}')
        os.rename(src, dst)
    print('Renamed', len(files), 'files.')


if __name__ == '__main__':
    main()
