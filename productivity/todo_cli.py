#!/usr/bin/env python3
"""One-click: tiny to-do list stored in todos.txt (add / list / done)."""
from datetime import datetime
from pathlib import Path

FILE = Path('todos.txt')


def load():
    if not FILE.exists():
        return []
    return [line.rstrip('\n') for line in FILE.read_text(encoding='utf-8').splitlines() if line.strip()]


def save(lines):
    FILE.write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main():
    todos = load()
    action = input('Action - add / list / done / clear (Enter = list): ').strip().lower() or 'list'
    if action == 'add':
        text = input('New task: ').strip()
        if text:
            todos.append(f'[ ] {datetime.now():%Y-%m-%d} {text}')
            save(todos)
            print('Added.')
    elif action == 'done':
        for i, item in enumerate(todos, 1):
            print(f'  {i}. {item}')
        pick = input('Number of the task done: ').strip()
        if pick.isdigit() and 1 <= int(pick) <= len(todos):
            todos[int(pick) - 1] = todos[int(pick) - 1].replace('[ ]', '[x]', 1)
            save(todos)
            print('Marked done.')
    elif action == 'clear':
        todos = [t for t in todos if not t.startswith('[x]')]
        save(todos)
        print('Cleared completed tasks.')
    if action == 'list' or True:
        open_tasks = [t for t in todos if t.startswith('[ ]')]
        print(f'\nOpen tasks: {len(open_tasks)}')
        for item in todos:
            print('  ', item)


if __name__ == '__main__':
    main()
