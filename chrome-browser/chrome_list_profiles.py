#!/usr/bin/env python3
"""One-click: list every existing Chrome profile with its display name."""
import json
import os
import sys
from pathlib import Path


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Google' / 'Chrome'
    return Path.home() / '.config' / 'google-chrome'


def main():
    local_state = user_data_dir() / 'Local State'
    if not local_state.exists():
        print('Chrome user data not found at:', user_data_dir())
        sys.exit(1)
    try:
        data = json.loads(local_state.read_text(encoding='utf-8'))
    except Exception as exc:
        print('Could not read Local State:', exc)
        sys.exit(1)
    cache = data.get('profile', {}).get('info_cache', {})
    if not cache:
        print('No profiles found.')
        sys.exit(1)
    print('\nYour Chrome profiles:\n')
    for dir_name, info in cache.items():
        name = info.get('name', '(unnamed)')
        account = info.get('user_name', 'local profile')
        print(f'  {dir_name:<12}  {name:<25}  {account}')
    print(f'\nTotal: {len(cache)} profiles')


if __name__ == '__main__':
    main()
