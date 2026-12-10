#!/usr/bin/env python3
"""One-click launcher: interactive menu for every script in this repo.

Run:  python run.py
Pick a number, press Enter - the script runs in place. Type q to quit.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXCLUDE = {'.git', '.github', '__pycache__', 'output', 'downloads'}


def collect_scripts():
    found = []
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name not in EXCLUDE):
        for script in sorted(folder.glob('*.py')):
            if script.name != '__init__.py' and script.name != 'run.py':
                found.append((folder.name, script))
    return found


def main():
    scripts = collect_scripts()
    print()
    print('=' * 64)
    print(f'  ONE-CLICK AUTOMATION HUB - {len(scripts)} scripts ready')
    print('=' * 64)
    index = 1
    by_category = {}
    for category, path in scripts:
        by_category.setdefault(category, []).append((index, path))
        index += 1
    for category, items in by_category.items():
        print(f'\n[{category}]  ({len(items)} scripts)')
        for number, path in items:
            print(f'  {number:>4}. {path.stem}')
    print('\n   q. quit')
    choice = input('\nPick a number to run it: ').strip().lower()
    if choice in ('q', 'quit', ''):
        return
    if not choice.isdigit() or not (1 <= int(choice) <= len(scripts)):
        print('Invalid choice - run again and pick a number from the list.')
        return
    path = scripts[int(choice) - 1][1]
    print(f'\n--- running {path.name} (Ctrl+C to stop) ---\n')
    try:
        subprocess.run([sys.executable, str(path)])
    except KeyboardInterrupt:
        print('\nStopped.')
    print('\nDone.')


if __name__ == '__main__':
    main()
