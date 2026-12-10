#!/usr/bin/env python3
"""One-click: clear the pip cache and list outdated packages."""
import subprocess
import sys


def main():
    print('Clearing pip cache...')
    subprocess.run([sys.executable, '-m', 'pip', 'cache', 'purge'])
    print('\nChecking outdated packages (this can take a moment)...\n')
    subprocess.run([sys.executable, '-m', 'pip', 'list', '--outdated'])


if __name__ == '__main__':
    main()
