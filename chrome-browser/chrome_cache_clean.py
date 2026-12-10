#!/usr/bin/env python3
"""One-click: clear Chrome cache folders for all profiles (asks first).

Frees disk space. Does NOT touch passwords, history or bookmarks.
Close Chrome first for best results.
"""
import os
import shutil
import sys
from pathlib import Path


def user_data_dir():
    if os.name == 'nt':
        return Path(os.path.expandvars(r'%LocalAppData%\Google\Chrome\User Data'))
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'Google' / 'Chrome'
    return Path.home() / '.config' / 'google-chrome'


CACHE_DIRS = ['Cache', 'Cache Old', 'Code Cache', 'GPUCache',
              r'Service Worker\CacheStorage', r'Service Worker\ScriptCache']


def folder_size(path):
    total = 0
    for item in path.rglob('*'):
        try:
            if item.is_file():
                total += item.stat().st_size
        except OSError:
            pass
    return total


def main():
    root = user_data_dir()
    if not root.exists():
        print('Chrome user data not found:', root)
        sys.exit(1)
    targets = []
    for profile in root.iterdir():
        if not profile.is_dir():
            continue
        for cache_name in CACHE_DIRS:
            cache_dir = profile / cache_name
            if cache_dir.exists():
                targets.append(cache_dir)
    if not targets:
        print('No cache folders found - already clean.')
        return
    total_mb = sum(folder_size(t) for t in targets) / (1024 * 1024)
    print(f'Found {len(targets)} cache folders using {total_mb:.1f} MB.')
    answer = input('Type YES to delete them: ').strip().upper()
    if answer != 'YES':
        print('Cancelled - nothing deleted.')
        return
    freed = 0
    for target in targets:
        before = folder_size(target)
        shutil.rmtree(target, ignore_errors=True)
        freed += before
    print(f'Done. Freed about {freed / (1024 * 1024):.1f} MB.')


if __name__ == '__main__':
    main()
