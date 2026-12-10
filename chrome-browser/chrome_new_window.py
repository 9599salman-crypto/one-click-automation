#!/usr/bin/env python3
"""One-click: open a URL in a NEW Chrome window (uses your default profile)."""
import os
import subprocess
import sys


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
        import shutil
        for app in ('google-chrome', 'google-chrome-stable', 'chromium'):
            found = shutil.which(app)
            if found:
                return found
    return None


def main():
    chrome = chrome_exe()
    if not chrome:
        print('Chrome not found.')
        sys.exit(1)
    url = input('URL to open (Enter = google.com): ').strip() or 'https://www.google.com'
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    subprocess.Popen([chrome, '--new-window', url])
    print('New Chrome window opened.')


if __name__ == '__main__':
    main()
