#!/usr/bin/env python3
"""One-click: block distracting websites by editing the hosts file.

Needs Administrator rights. Backup of hosts is written first.
"""
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

SITES = ['www.youtube.com', 'youtube.com', 'www.reddit.com', 'reddit.com',
         'x.com', 'www.x.com', 'www.instagram.com', 'www.facebook.com']


def main():
    if os.name != 'nt':
        print('Windows-only (hosts path). Adjust path for /etc/hosts on Linux/macOS.')
        sys.exit(1)
    hosts = Path(os.path.expandvars(r'%SystemRoot%\System32\drivers\etc\hosts'))
    mode = input('block / unblock (Enter = block): ').strip().lower() or 'block'
    backup = hosts.with_suffix('.bak')
    shutil.copy2(hosts, backup)
    lines = hosts.read_text(encoding='utf-8', errors='ignore').splitlines()
    if mode == 'block':
        marker = '# --- focus block start ---'
        lines = [line for line in lines if 'focus block' not in line.lower()]
        lines += [marker]
        for site in SITES:
            lines.append(f'0.0.0.0 {site}')
        lines.append('# --- focus block end ---')
        print('Blocking', len(SITES), 'sites until unblock.')
    else:
        lines = [line for line in lines if 'focus block' not in line.lower()
                 and not any(line.strip().endswith(' ' + s) or line.strip() == f'0.0.0.0 {s}' for s in SITES)]
        print('Distracting sites unblocked.')
    try:
        hosts.write_text('\n'.join(lines) + '\n', encoding='utf-8')
        print('hosts file updated (backup at', backup, ')')
        print('Run ipconfig /flushdns and restart your browser for it to apply.')
    except PermissionError:
        sys.exit('Permission denied - run this script as Administrator.')


if __name__ == '__main__':
    main()
