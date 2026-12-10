#!/usr/bin/env python3
"""One-click: save installed packages to requirements.txt (pip freeze)."""
import subprocess
import sys


def main():
    result = subprocess.run([sys.executable, '-m', 'pip', 'freeze'],
                            capture_output=True, text=True)
    packages = [line for line in result.stdout.splitlines() if line.strip()]
    name = input('Output file (Enter = requirements.txt): ').strip() or 'requirements.txt'
    with open(name, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(sorted(packages)) + '\n')
    print(f'Saved {len(packages)} packages -> {name}')


if __name__ == '__main__':
    main()
