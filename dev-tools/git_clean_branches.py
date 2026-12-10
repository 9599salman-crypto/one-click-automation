#!/usr/bin/env python3
"""One-click: delete local branches already merged into main (asks first)."""
import subprocess
import sys


def main():
    result = subprocess.run(['git', 'branch', '--merged'],
                            capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit('Not a git repository (or git missing).')
    keep = ('main', 'master', '* ')
    merged = [line.strip() for line in result.stdout.splitlines()
              if line.strip() and not line.strip().startswith(keep)]
    if not merged:
        print('No merged branches to clean.')
        return
    print('Merged branches that can be deleted:')
    for branch in merged:
        print('  ', branch)
    if input('Delete them? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for branch in merged:
        subprocess.run(['git', 'branch', '-d', branch])
    print('Done.')


if __name__ == '__main__':
    main()
