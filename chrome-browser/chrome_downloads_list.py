#!/usr/bin/env python3
"""One-click: list recent Chrome downloads (name, size, target path)."""
import os
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Google' / 'Chrome'
    return Path.home() / '.config' / 'google-chrome'


def main():
    profile = input('Profile folder name (Enter = Default): ').strip() or 'Default'
    history = user_data_dir() / profile / 'History'
    if not history.exists():
        print('History not found for profile:', profile)
        sys.exit(1)
    tmp = Path(tempfile.gettempdir()) / 'chrome_dl_copy.db'
    shutil.copy2(history, tmp)
    try:
        con = sqlite3.connect(tmp)
        rows = con.execute(
            'SELECT target_path, total_bytes, state FROM downloads '
            'ORDER BY start_time DESC LIMIT 40'
        ).fetchall()
        con.close()
    finally:
        tmp.unlink(missing_ok=True)
    if not rows:
        print('No downloads recorded.')
        return
    print('\nRecent downloads:\n')
    for path, size, state in rows:
        size_mb = size / (1024 * 1024) if size else 0
        status = {1: 'done', 2: 'in progress', 4: 'interrupted'}.get(state, f'state {state}')
        print(f'  [{status:>11}] {size_mb:8.1f} MB  {Path(path).name}')


if __name__ == '__main__':
    main()
