#!/usr/bin/env python3
"""One-click: list Firefox profiles (reads profiles.ini)."""
import configparser
import os
import sys
from pathlib import Path


def firefox_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%APPDATA%\Mozilla\Firefox'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Firefox'
    return Path.home() / '.mozilla' / 'firefox'


def main():
    ini = firefox_dir() / 'profiles.ini'
    if not ini.exists():
        print('Firefox profiles.ini not found at:', ini)
        sys.exit(1)
    parser = configparser.ConfigParser()
    parser.read(ini, encoding='utf-8')
    print('\nFirefox profiles:\n')
    found = 0
    for section in parser.sections():
        if not section.lower().startswith('profile'):
            continue
        data = parser[section]
        name = data.get('Name', section)
        path = data.get('Path', '?')
        is_default = data.get('Default', '') in ('1', 'true')
        flag = '  [default]' if is_default else ''
        print(f'  {name:<20} {path}{flag}')
        found += 1
    print(f'\nTotal: {found} profiles')
    print('Open one with:  firefox -P "profile name"  (or use firefox_open_profile.py)')


if __name__ == '__main__':
    main()
