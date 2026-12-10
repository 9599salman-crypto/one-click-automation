#!/usr/bin/env python3
"""One-click: open EVERY Edge profile, each in its own window."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path


def edge_exe():
    if os.name == 'nt':
        for base in (r'%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe',
                     r'%ProgramFiles%\Microsoft\Edge\Application\msedge.exe'):
            path = os.path.expandvars(base)
            if os.path.exists(path):
                return path
    elif sys.platform == 'darwin':
        path = '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge'
        if os.path.exists(path):
            return path
    else:
        import shutil
        found = shutil.which('microsoft-edge')
        if found:
            return found
    return None


def main():
    edge = edge_exe()
    if not edge:
        print('Edge not found.')
        sys.exit(1)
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
    print(f'Opening {len(cache)} Edge profiles...')
    for dir_name in cache:
        print(f'  - {dir_name}')
        subprocess.Popen([edge, f'--profile-directory={dir_name}'])
        time.sleep(0.7)
    print('Done.')


if __name__ == '__main__':
    main()
