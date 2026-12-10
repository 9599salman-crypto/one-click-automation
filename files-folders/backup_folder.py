#!/usr/bin/env python3
"""One-click: zip a folder into backups/<name>_<timestamp>.zip."""
import os
import zipfile
from datetime import datetime


def main():
    folder = input('Folder to back up (Enter = current): ').strip() or '.'
    if not os.path.isdir(folder):
        print('Folder not found:', folder)
        return
    backup_dir = os.path.join(os.path.dirname(os.path.abspath(folder)), 'backups')
    os.makedirs(backup_dir, exist_ok=True)
    name = os.path.basename(os.path.abspath(folder).rstrip('/\\'))
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    out = os.path.join(backup_dir, f'{name}_{stamp}.zip')
    count = 0
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, names in os.walk(folder):
            dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__', 'backups')]
            for fname in names:
                full = os.path.join(root, fname)
                zf.write(full, os.path.relpath(full, folder))
                count += 1
    print(f'Backup: {out} ({count} files, {os.path.getsize(out) / (1024 * 1024):.1f} MB)')


if __name__ == '__main__':
    main()
