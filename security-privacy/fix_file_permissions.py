#!/usr/bin/env python3
"""One-click: lock down sensitive files (.env, keys) to owner-only access."""
import os
import stat
import sys

SENSITIVE = ('.env', '.env.local', 'id_rsa', 'id_ed25519', '*.pem', '*.key',
             'credentials.json', 'service-account.json')


def is_sensitive(name):
    if name in ('.env', '.env.local', 'id_rsa', 'id_ed25519'):
        return True
    return name.endswith(('.pem', '.key')) or name in ('credentials.json', 'service-account.json')


def main():
    if os.name == 'nt':
        print('Windows keeps permissions via ACLs; this script is for macOS/Linux.')
        sys.exit(1)
    folder = input('Folder to scan (Enter = current): ').strip() or '.'
    fixed = 0
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d != '.git']
        for name in names:
            if is_sensitive(name):
                path = os.path.join(root, name)
                os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
                print('  chmod 600', path)
                fixed += 1
    print(f'{fixed} sensitive files locked to owner-only.' if fixed else 'No sensitive files found.')


if __name__ == '__main__':
    main()
