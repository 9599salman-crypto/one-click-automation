#!/usr/bin/env python3
"""One-click: open a new Chrome incognito window (optionally with a URL)."""
import os
import subprocess
import sys
import urllib.parse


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
    query = input('URL to open in incognito (Enter = blank): ').strip()
    cmd = [chrome, '--incognito']
    if query:
        if not query.startswith(('http://', 'https://')):
            query = 'https://' + query
            if ' ' in query or '.' not in query:
                query = 'https://www.google.com/search?q=' + urllib.parse.quote_plus(query.replace('https://', ''))
        cmd.append(query)
    subprocess.Popen(cmd)
    print('Incognito window launched.')


if __name__ == '__main__':
    main()
