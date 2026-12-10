#!/usr/bin/env python3
"""One-click: zip a whole folder into <folder-name>.zip."""
import os
import zipfile


def main():
    folder = input('Folder to zip (Enter = current): ').strip() or '.'
    if not os.path.isdir(folder):
        print('Folder not found:', folder)
        return
    out = os.path.abspath(folder.rstrip('/\\').split(os.sep)[-1] + '.zip')
    count = 0
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, names in os.walk(folder):
            dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__')]
            for name in names:
                full = os.path.join(root, name)
                rel = os.path.relpath(full, folder)
                zf.write(full, os.path.join(os.path.basename(folder), rel))
                count += 1
    print(f'Zipped {count} files -> {out}')


if __name__ == '__main__':
    main()
