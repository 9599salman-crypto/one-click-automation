#!/usr/bin/env python3
"""One-click: create a virtualenv here and print the activate command."""
import os
import subprocess
import sys
import venv


def main():
    name = input('venv name (Enter = .venv): ').strip() or '.venv'
    if os.path.exists(os.path.join(name, 'Scripts', 'python.exe')) or \
       os.path.exists(os.path.join(name, 'bin', 'python')):
        print(f'{name} already exists.')
        return
    print(f'Creating {name} ...')
    venv.EnvBuilder(with_pip=True).create(name)
    activate = os.path.join(name, 'Scripts', 'activate') if os.name == 'nt' \
        else os.path.join(name, 'bin', 'activate')
    print('\nDone. Activate it with:')
    if os.name == 'nt':
        print(f'  {activate}')
    else:
        print(f'  source {activate}')


if __name__ == '__main__':
    main()
