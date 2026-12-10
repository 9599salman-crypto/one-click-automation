#!/usr/bin/env python3
"""One-click: open one Chrome profile by name (fuzzy match, asks which one)."""
import json
import os
import subprocess
import sys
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
        import shutil
        for name in ('google-chrome', 'google-chrome-stable', 'chromium'):
            found = shutil.which(name)
            if found:
                return found
    return None


def profiles():
    root = (Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
            if os.name == 'nt' else
            (Path.home() / 'Library/Application Support/Google/Chrome'
             if sys.platform == 'darwin' else Path.home() / '.config/google-chrome'))
    local_state = root / 'Local State'
    if not local_state.exists():
        return []
    data = json.loads(local_state.read_text(encoding='utf-8'))
    cache = data.get('profile', {}).get('info_cache', {})
    return [(d, info.get('name', d)) for d, info in cache.items()]


def main():
    profiles_list = profiles()
    if not profiles_list:
        print('No Chrome profiles found.')
        sys.exit(1)
    print('\nAvailable profiles:')
    for i, (dir_name, name) in enumerate(profiles_list, 1):
        print(f'  {i}. {name}  ({dir_name})')
    query = input('\nProfile name or number (Enter = first): ').strip().lower()
    if not query:
        chosen = profiles_list[0]
    elif query.isdigit() and 1 <= int(query) <= len(profiles_list):
        chosen = profiles_list[int(query) - 1]
    else:
        chosen = next(((d, n) for d, n in profiles_list if query in n.lower() or query in d.lower()),
                      profiles_list[0])
    chrome = chrome_exe()
    if not chrome:
        print('Chrome not found.')
        sys.exit(1)
    print(f'Opening profile: {chosen[1]}')
    subprocess.Popen([chrome, f'--profile-directory={chosen[0]}'])


if __name__ == '__main__':
    main()
