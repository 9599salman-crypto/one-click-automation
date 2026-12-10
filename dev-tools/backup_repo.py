#!/usr/bin/env python3
"""One-click: zip a project folder excluding .git, node_modules, venvs."""
import os
import zipfile


def main():
    folder = input('Project folder (Enter = current): ').strip() or '.'
    if not os.path.isdir(folder):
        sys.exit('Folder not found: ' + folder)
    skip = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'dist', 'build'}
    out = os.path.abspath(os.path.basename(os.path.abspath(folder)) + '_backup.zip')
    count = 0
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, names in os.walk(folder):
            dirs[:] = [d for d in dirs if d not in skip]
            for name in names:
                full = os.path.join(root, name)
                zf.write(full, os.path.relpath(full, folder))
                count += 1
    print(f'Backed up {count} files -> {out} '
          f'({os.path.getsize(out) / (1024 * 1024):.1f} MB)')


if __name__ == '__main__':
    main()
