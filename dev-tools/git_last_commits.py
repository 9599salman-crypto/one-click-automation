#!/usr/bin/env python3
"""One-click: pretty print the last N commits of the current repo."""
import subprocess


def main():
    count = input('How many commits (Enter = 10): ').strip()
    count = count if count.isdigit() else '10'
    subprocess.run(['git', 'log', f'-{count}', '--pretty=format:%h %ad %an  %s',
                    '--date=short'])
    print()


if __name__ == '__main__':
    main()
