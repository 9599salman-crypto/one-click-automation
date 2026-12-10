#!/usr/bin/env python3
"""One-click: list programs currently listening on TCP ports (netstat parse)."""
import os
import subprocess
import sys


def main():
    if os.name == 'nt':
        result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
        lines = [line for line in result.stdout.splitlines()
                 if 'LISTENING' in line]
    else:
        result = subprocess.run(['ss', '-tlnp'], capture_output=True, text=True)
        lines = [line for line in result.stdout.splitlines()[1:] if 'LISTEN' in line]
    if not lines:
        print('No listening sockets found (or netstat/ss unavailable).')
        return
    print(f'{len(lines)} listening sockets:\n')
    for line in lines[:40]:
        print('  ', ' '.join(line.split())[:110])


if __name__ == '__main__':
    main()
