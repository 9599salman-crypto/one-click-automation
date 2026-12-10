#!/usr/bin/env python3
"""One-click: build a standup note (yesterday / today / blockers) and save it."""
from datetime import datetime
from pathlib import Path


def ask(label):
    print(f'{label} (one item per line, empty line to finish):')
    items = []
    while True:
        line = input('  - ').strip()
        if not line:
            return items
        items.append(line)


def bullets(items, fallback):
    return [f'- {item}' for item in items] or [fallback]


def main():
    print('=== Standup builder ===\n')
    yesterday = ask('Yesterday')
    today = ask('Today')
    blockers = ask('Blockers')
    lines = [f'# Standup - {datetime.now():%Y-%m-%d}', '',
             '## Yesterday', *bullets(yesterday, '- (nothing recorded)'), '',
             '## Today', *bullets(today, '- (nothing recorded)'), '',
             '## Blockers', *bullets(blockers, '- none')]
    folder = Path('standups')
    folder.mkdir(exist_ok=True)
    path = folder / f'{datetime.now():%Y-%m-%d}.md'
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\nSaved ->', path.resolve())
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
