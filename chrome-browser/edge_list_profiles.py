#!/usr/bin/env python3
"""One-click: list every existing Microsoft Edge profile."""
import json
import os
import sys
from pathlib import Path


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Microsoft\Edge\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Microsoft Edge'
    return Path.home() / '.config' / 'microsoft-edge'


def main():
    local_state = user_data_dir() / 'Local State'
    if not local_state.exists():
        print('Edge user data not found at:', user_data_dir())
        sys.exit(1)
    data = json.loads(local_state.read_text(encoding='utf-8'))
    cache = data.get('profile', {}).get('info_cache', {})
    if not cache:
        print('No Edge profiles found.')
        sys.exit(1)
    print('\nYour Edge profiles:\n')
    for dir_name, info in cache.items():
        print(f'  {dir_name:<12}  {info.get("name", "(unnamed)")}')
    print(f'\nTotal: {len(cache)} profiles')


if __name__ == '__main__':
    main()
