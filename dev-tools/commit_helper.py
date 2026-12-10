#!/usr/bin/env python3
"""One-click: review changes, write a message, commit (optionally push)."""
import subprocess
import sys


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True)


def main():
    status = git('status', '--short')
    if status.returncode != 0:
        sys.exit('Not a git repository.')
    lines = status.stdout.strip().splitlines()
    if not lines:
        print('Working tree clean - nothing to commit.')
        return
    print(f'{len(lines)} changed files:')
    for line in lines[:20]:
        print('  ', line)
    if input('\nStage everything? [Y/n]: ').strip().lower() in ('n', 'no'):
        print('Cancelled.')
        return
    subprocess.run(['git', 'add', '-A'])
    message = input('Commit message: ').strip()
    if not message:
        sys.exit('No message - cancelled.')
    result = git('commit', '-m', message)
    if result.returncode != 0:
        sys.exit('Commit failed: ' + (result.stderr or result.stdout)[:200])
    print('Committed.')
    if input('Push now? [y/N]: ').strip().lower().startswith('y'):
        subprocess.run(['git', 'push'])
        print('Pushed.')


if __name__ == '__main__':
    main()
