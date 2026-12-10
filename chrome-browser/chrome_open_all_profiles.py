#!/usr/bin/env python3
"""One-click: open EVERY existing Chrome profile, each in its own window.

This is the "open all windows on Chrome existing profiles" launcher.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path


def chrome_exe():
    if os.name == 'nt':
        candidates = [
            os.path.expandvars(r'%ProgramFiles%\Google\Chrome\Application\chrome.exe'),
            os.path.expandvars(r'%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe'),
            os.path.expandvars(r'%LocalAppData%\Google\Chrome\Application\chrome.exe'),
        ]
        for path in candidates:
            if os.path.exists(path):
                return path
    elif sys.platform == 'darwin':
        path = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
        if os.path.exists(path):
            return path
    else:
        import shutil
        for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
            found = shutil.which(name)
            if found:
                return found
    return None


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Google' / 'Chrome'
    return Path.home() / '.config' / 'google-chrome'


def profile_names():
    local_state = user_data_dir() / 'Local State'
    if not local_state.exists():
        return []
    try:
        data = json.loads(local_state.read_text(encoding='utf-8'))
        cache = data.get('profile', {}).get('info_cache', {})
        return [(d, info.get('name', d)) for d, info in cache.items()]
    except Exception as exc:
        print('Could not read Chrome profiles:', exc)
        return []


def main():
    chrome = chrome_exe()
    if not chrome:
        print('Chrome not found. Is it installed?')
        sys.exit(1)
    profiles = profile_names()
    if not profiles:
        print('No Chrome profiles found in', user_data_dir())
        sys.exit(1)
    print(f'Opening {len(profiles)} Chrome profiles in separate windows...')
    for dir_name, name in profiles:
        print(f'  - {name} ({dir_name})')
        subprocess.Popen([chrome, f'--profile-directory={dir_name}'])
        time.sleep(0.7)
    print('Done. All profile windows launched.')


if __name__ == '__main__':
    main()
