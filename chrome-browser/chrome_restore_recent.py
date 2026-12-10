#!/usr/bin/env python3
"""One-click: reopen your recent Chrome history items as tabs (session rescue).

After a crash: enter how many pages you want back, they open as new tabs.
"""
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path


def chrome_exe():
    if os.name == 'nt':
        for base in (r'%ProgramFiles%\Google\Chrome\Application\chrome.exe',
                     r'%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe',
                     r'%LocalAppData%\Google\Chrome\Application\chrome.exe'):
            path = os.path.expandvars(base)
            if os.path.exists(path):
                return path
    elif sys.platform == 'darwin':
        path = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
        if os.path.exists(path):
            return path
    else:
        import shutil as s
        for app in ('google-chrome', 'google-chrome-stable', 'chromium'):
            found = s.which(app)
            if found:
                return found
    return None


def main():
    profile = input('Profile folder name (Enter = Default): ').strip() or 'Default'
    history = (Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data')) if os.name == 'nt'
               else Path.home() / 'Library/Application Support/Google/Chrome') / profile / 'History'
    if not history.exists():
        print('History not found for profile:', profile)
        sys.exit(1)
    count = input('How many recent pages to reopen? (Enter = 10): ').strip()
    count = int(count) if count.isdigit() else 10
    tmp = Path(tempfile.gettempdir()) / 'chrome_restore_copy.db'
    shutil.copy2(history, tmp)
    try:
        con = sqlite3.connect(tmp)
        rows = con.execute(
            'SELECT url FROM urls ORDER BY last_visit_time DESC LIMIT ?', (count,)
        ).fetchall()
        con.close()
    finally:
        tmp.unlink(missing_ok=True)
    urls = [url for (url,) in rows if url.startswith('http')]
    if not urls:
        print('Nothing to restore.')
        return
    chrome = chrome_exe()
    if not chrome:
        print('Chrome not found.')
        sys.exit(1)
    print(f'Reopening {len(urls)} pages as tabs...')
    subprocess.Popen([chrome, *urls])


if __name__ == '__main__':
    main()
