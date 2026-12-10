#!/usr/bin/env python3
"""One-click: open one Edge profile by name or number."""
import json
import os
import subprocess
import sys
from pathlib import Path


def main():
    if os.name == 'nt':
        root = Path(os.path.expandvars(r'%LocalAppData%\Microsoft\Edge\User Data'))
    elif sys.platform == 'darwin':
        root = Path.home() / 'Library' / 'Application Support' / 'Microsoft Edge'
    else:
        root = Path.home() / '.config' / 'microsoft-edge'
    local_state = root / 'Local State'
    if not local_state.exists():
        print('No Edge profiles found.')
        sys.exit(1)
    data = json.loads(local_state.read_text(encoding='utf-8'))
    cache = data.get('profile', {}).get('info_cache', {})
    items = list(cache.items())
    if not items:
        print('No Edge profiles found.')
        sys.exit(1)
    print('\nEdge profiles:')
    for i, (dir_name, info) in enumerate(items, 1):
        print(f'  {i}. {info.get("name", dir_name)}  ({dir_name})')
    pick = input('\nNumber or name (Enter = first): ').strip().lower()
    if pick.isdigit() and 1 <= int(pick) <= len(items):
        chosen = items[int(pick) - 1][0]
    else:
        chosen = next((d for d, info in items if pick in info.get('name', '').lower() or pick in d.lower()),
                      items[0][0])
    if os.name == 'nt':
        for base in (r'%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe',
                     r'%ProgramFiles%\Microsoft\Edge\Application\msedge.exe'):
            edge = os.path.expandvars(base)
            if os.path.exists(edge):
                break
        else:
            print('Edge not found.')
            sys.exit(1)
    elif sys.platform == 'darwin':
        edge = '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge'
    else:
        import shutil
        edge = shutil.which('microsoft-edge')
    if not edge or not os.path.exists(edge):
        print('Edge not found.')
        sys.exit(1)
    print('Opening Edge profile:', chosen)
    subprocess.Popen([edge, f'--profile-directory={chosen}'])


if __name__ == '__main__':
    main()
