#!/usr/bin/env python3
"""One-click: push every repo that has commits ahead of origin."""
import os
import subprocess
import sys


def main():
    root = input('Root folder (Enter = current): ').strip() or '.'
    repos = []
    for dirpath, dirnames, _names in os.walk(root):
        if '.git' in dirnames:
            repos.append(dirpath)
            dirnames.remove('.git')
    for repo in repos:
        ahead = subprocess.run(['git', 'rev-list', '--count', '@{u}..HEAD'],
                               cwd=repo, capture_output=True, text=True)
        if ahead.returncode != 0 or ahead.stdout.strip() == '0':
            print(f'{os.path.relpath(repo, root):<40} nothing to push')
            continue
        result = subprocess.run(['git', 'push'], cwd=repo, capture_output=True, text=True)
        print(f'{os.path.relpath(repo, root):<40} pushed ({ahead.stdout.strip()} commits)')
        if result.returncode != 0:
            print('   !', (result.stderr or result.stdout).strip().splitlines()[-1][:90])


if __name__ == '__main__':
    main()
