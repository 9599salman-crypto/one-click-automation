#!/usr/bin/env python3
"""One-click: show your most visited Chrome pages (reads history database).

Read-only: works even while Chrome is running (it copies the DB first).
"""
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
    tmp = Path(tempfile.gettempdir()) / 'chrome_history_copy.db'
    shutil.copy2(history, tmp)
    try:
        con = sqlite3.connect(tmp)
        rows = con.execute(
            'SELECT url, title, visit_count FROM urls ORDER BY visit_count DESC LIMIT 30'
        ).fetchall()
        con.close()
    finally:
        tmp.unlink(missing_ok=True)
    if not rows:
        print('No history entries found.')
        return
    print('\nTop 30 most visited pages:\n')
    for url, title, count in rows:
        print(f'  {count:>6} x  {(title or url)[:70]}')
        print(f'           {url[:90]}')


if __name__ == '__main__':
    main()
