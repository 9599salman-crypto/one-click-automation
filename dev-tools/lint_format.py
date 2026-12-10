#!/usr/bin/env python3
"""One-click: run ruff or flake8 + black on the project, whichever exists."""
import shutil
import subprocess
import sys


def main():
    target = input('Target file/folder (Enter = .): ').strip() or '.'
    linter = shutil.which('ruff') or shutil.which('flake8')
    if linter:
        print(f'Running {os.path.basename(linter) if False else linter.split(chr(92))[-1].split("/")[-1]}...')
        subprocess.run([linter, target])
    else:
        print('No ruff/flake8 installed - skip. (pip install ruff)')
    black = shutil.which('black')
    if black:
        answer = input('Run black to auto-format? [y/N]: ').strip().lower()
        if answer.startswith('y'):
            subprocess.run([black, target])
    else:
        print('(black not installed - skip. pip install black)')


import os  # noqa: E402


if __name__ == '__main__':
    main()
