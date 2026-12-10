#!/usr/bin/env python3
"""One-click: show git status of every repo under a folder."""
import os
import subprocess
import sys


def main():
    root = input('Root folder (Enter = current): ').strip() or '.'
    repos = []
    for dirpath, dirnames, _names in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('node_modules', '.venv', '__pycache__')]
        if '.git' in dirnames:
            repos.append(dirpath)
            dirnames.remove('.git')
    if not repos:
        print('No git repositories found under', os.path.abspath(root))
        sys.exit(1)
    for repo in repos:
        result = subprocess.run(['git', 'status', '--short', '--branch'],
                                cwd=repo, capture_output=True, text=True)
        first = result.stdout.splitlines()[:1]
        changes = len(result.stdout.splitlines()) - len(first)
        flag = 'DIRTY' if changes else 'clean'
        print(f'\n[{flag}] {os.path.relpath(repo, root)}')
        for line in result.stdout.splitlines()[:8]:
            print('   ', line)


if __name__ == '__main__':
    main()
