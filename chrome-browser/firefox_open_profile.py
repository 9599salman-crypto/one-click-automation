#!/usr/bin/env python3
"""One-click: launch Firefox with a chosen profile (firefox -P name)."""
import configparser
import os
import subprocess
import sys
from pathlib import Path


def firefox_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%APPDATA%\Mozilla\Firefox'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Firefox'
    return Path.home() / '.mozilla' / 'firefox'


def firefox_exe():
    if os.name == 'nt':
        for base in (r'%ProgramFiles%\Mozilla Firefox\firefox.exe',
                     r'%ProgramFiles(x86)%\Mozilla Firefox\firefox.exe'):
            path = os.path.expandvars(base)
            if os.path.exists(path):
                return path
    elif sys.platform == 'darwin':
        path = '/Applications/Firefox.app/Contents/MacOS/firefox'
        if os.path.exists(path):
            return path
    else:
        import shutil
        found = shutil.which('firefox')
        if found:
            return found
    return None


def main():
    ini = firefox_dir() / 'profiles.ini'
    if not ini.exists():
        print('Firefox not installed or no profiles yet.')
        sys.exit(1)
    parser = configparser.ConfigParser()
    parser.read(ini, encoding='utf-8')
    names = [parser[s].get('Name') for s in parser.sections()
             if s.lower().startswith('profile') and parser[s].get('Name')]
    if not names:
        print('No named Firefox profiles found.')
        sys.exit(1)
    print('\nFirefox profiles:')
    for i, name in enumerate(names, 1):
        print(f'  {i}. {name}')
    pick = input('\nNumber or name (Enter = first): ').strip().lower()
    if pick.isdigit() and 1 <= int(pick) <= len(names):
        chosen = names[int(pick) - 1]
    else:
        chosen = next((n for n in names if pick in n.lower()), names[0])
    exe = firefox_exe()
    if not exe:
        print('firefox executable not found.')
        sys.exit(1)
    print(f'Launching Firefox profile: {chosen}')
    subprocess.Popen([exe, '-P', chosen])


if __name__ == '__main__':
    main()
