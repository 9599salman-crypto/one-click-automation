#!/usr/bin/env python3
"""One-click: open many URLs at once - paste them, one per line.

End with an empty line. Great for morning routines.
"""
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
    print('Paste URLs one per line. Empty line to start:')
    urls = []
    while True:
        line = input().strip()
        if not line:
            break
        if not line.startswith(('http://', 'https://')):
            line = 'https://' + line
        urls.append(line)
    if not urls:
        print('No URLs given.')
        sys.exit(1)
    print(f'Opening {len(urls)} tabs...')
    subprocess.Popen([chrome, *urls])
    print('All tabs launched.')


if __name__ == '__main__':
    main()
