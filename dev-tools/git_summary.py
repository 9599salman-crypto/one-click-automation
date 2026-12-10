#!/usr/bin/env python3
"""One-click: one-screen summary of the current repo (branch, ahead/behind, dirt)."""
import subprocess


def git(*args):
    result = subprocess.run(['git', *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def main():
    branch = git('rev-parse', '--abbrev-ref', 'HEAD')
    if branch is None:
        print('Not a git repository.')
        return
    print('Branch     :', branch)
    upstream = git('rev-parse', '--abbrev-ref', '--symbolic-full-name', '@{u}')
    print('Upstream   :', upstream or '(none set)')
    if upstream:
        counts = git('rev-list', '--left-right', '--count', f'{upstream}...HEAD')
        if counts:
            behind, ahead = counts.split()
            print(f'Ahead/Behind: +{ahead} / -{behind}')
    status = git('status', '--short')
    changes = len(status.splitlines()) if status else 0
    print('Uncommitted:', changes, 'files')
    if status:
        for line in status.splitlines()[:10]:
            print('   ', line)


if __name__ == '__main__':
    main()
