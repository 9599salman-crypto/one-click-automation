#!/usr/bin/env python3
"""One-click: back up every Chrome profile bookmarks + settings into one zip.

Small and fast: it copies Bookmarks, Preferences and History, not caches.
Close Chrome first so the files are not locked.
"""
import os
import sys
import zipfile
from datetime import datetime
from pathlib import Path


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Google' / 'Chrome'
    return Path.home() / '.config' / 'google-chrome'


WANT = ['Bookmarks', 'Preferences', 'History']


def main():
    root = user_data_dir()
    if not root.exists():
        print('Chrome user data not found:', root)
        sys.exit(1)
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    out = Path(f'chrome_backup_{stamp}.zip')
    count = 0
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zf:
        local_state = root / 'Local State'
        if local_state.exists():
            try:
                zf.write(local_state, 'Local State')
            except PermissionError:
                print('  skipped Local State (Chrome has it locked)')
        for profile in sorted(p for p in root.iterdir() if p.is_dir()):
            for name in WANT:
                file = profile / name
                if file.exists():
                    try:
                        zf.write(file, f'{profile.name}/{name}')
                        count += 1
                    except PermissionError:
                        print(f'  skipped {profile.name}/{name} (locked - close Chrome and retry)')
    size_mb = out.stat().st_size / (1024 * 1024)
    print(f'Backed up {count} files -> {out.resolve()} ({size_mb:.1f} MB)')


if __name__ == '__main__':
    main()
