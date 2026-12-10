#!/usr/bin/env python3
"""One-click: split a folder's files into chunks of N (chunk_01, chunk_02 ...)."""
import os
import shutil


def main():
    folder = input('Folder to split (Enter = current): ').strip() or '.'
    size = input('Files per chunk (Enter = 100): ').strip()
    size = int(size) if size.isdigit() else 100
    files = [f for f in sorted(os.listdir(folder))
             if os.path.isfile(os.path.join(folder, f)) and f != os.path.basename(__file__)]
    if not files:
        print('No files to split.')
        return
    chunks = (len(files) + size - 1) // size
    print(f'{len(files)} files -> {chunks} chunks of up to {size}.')
    if input('Proceed? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for index, name in enumerate(files):
        chunk = index // size + 1
        dest_dir = os.path.join(folder, f'chunk_{chunk:02d}')
        os.makedirs(dest_dir, exist_ok=True)
        shutil.move(os.path.join(folder, name), os.path.join(dest_dir, name))
    print(f'Done. Created {chunks} chunk folders.')


if __name__ == '__main__':
    main()
