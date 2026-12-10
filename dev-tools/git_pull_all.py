#!/usr/bin/env python3
"""One-click: git pull every repo under a folder."""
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
    if not repos:
        print('No repos found.')
        sys.exit(1)
    for repo in repos:
        result = subprocess.run(['git', 'pull', '--ff-only'], cwd=repo,
                                capture_output=True, text=True)
        status = 'updated' if 'up to date' not in result.stdout.lower() else 'already current'
        print(f'{os.path.relpath(repo, root):<40} {status}')
        if result.returncode != 0:
            print('   !', (result.stdout + result.stderr).strip().splitlines()[-1][:80])


if __name__ == '__main__':
    main()
