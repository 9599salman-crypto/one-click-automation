#!/usr/bin/env python3
"""One-click: count lines of code per file type in a project."""
import os
from collections import Counter


def main():
    folder = input('Project folder (Enter = current): ').strip() or '.'
    skip_dirs = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'dist', 'build'}
    counts = Counter()
    files = Counter()
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for name in names:
            ext = os.path.splitext(name)[1].lower()
            if ext in ('.py', '.js', '.ts', '.tsx', '.jsx', '.html', '.css', '.md',
                       '.json', '.yaml', '.yml', '.go', '.rs', '.java', '.sh', '.sql'):
                try:
                    with open(os.path.join(root, name), encoding='utf-8', errors='ignore') as fh:
                        lines = sum(1 for _line in fh)
                    counts[ext] += lines
                    files[ext] += 1
                except OSError:
                    pass
    total = 0
    print(f'\n{"type":<8}{"files":>7}{"lines":>10}')
    for ext, lines in counts.most_common():
        print(f'{ext:<8}{files[ext]:>7}{lines:>10,}')
        total += lines
    print(f'{"TOTAL":<8}{sum(files.values()):>7}{total:>10,}')


if __name__ == '__main__':
    main()
