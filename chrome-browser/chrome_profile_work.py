#!/usr/bin/env python3
"""One-click: open the Work profile with its usual tabs, isolated from your other Chrome profiles.

If the profile does not exist yet, Chrome creates it on first launch.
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
        print('Chrome not found. Is it installed?')
        sys.exit(1)
    profile = 'Work Profile'
    tabs = [
        'https://mail.google.com',
        'https://calendar.google.com',
        'https://drive.google.com',
        'https://meet.google.com',
    ]
    print(f'Opening {profile} with {len(tabs)} tabs...')
    subprocess.Popen([chrome, f'--profile-directory={profile}', *tabs])
    print('Launched. This profile keeps its own cookies and history.')


if __name__ == '__main__':
    main()
