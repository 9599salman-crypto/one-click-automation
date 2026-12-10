#!/usr/bin/env python3
"""One-click: kill whatever program is holding a port (dev's best friend)."""
import os
import re
import subprocess
import sys


def find_pid(port):
    if os.name == 'nt':
        result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
        for line in result.stdout.splitlines():
            if re.search(rf':{port}\s.*LISTENING', line):
                return line.split()[-1]
    else:
        result = subprocess.run(['lsof', '-t', f'-i:{port}'], capture_output=True, text=True)
        pid = result.stdout.strip().splitlines()
        return pid[0] if pid else None
    return None


def main():
    port = input('Port number (e.g. 8000): ').strip()
    if not port.isdigit():
        sys.exit('Give a numeric port.')
    pid = find_pid(port)
    if not pid:
        print('Nothing is listening on port', port)
        return
    try:
        name = subprocess.run(['tasklist', '/FI', f'PID eq {pid}'],
                              capture_output=True, text=True).stdout if os.name == 'nt' else ''
    except OSError:
        name = ''
    print(f'Port {port} is held by PID {pid} {name.splitlines()[3][:40] if len(name.splitlines()) > 3 else ""}')
    if input('Kill it? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    if os.name == 'nt':
        subprocess.run(['taskkill', '/F', '/PID', pid])
    else:
        subprocess.run(['kill', '-9', pid])
    print('Killed. Port is free now.')


if __name__ == '__main__':
    main()
