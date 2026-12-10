#!/usr/bin/env python3
"""One-click: print a folder tree (depth-limited, skips junk folders)."""
import os

SKIP = {'.git', 'node_modules', '__pycache__', '.venv', 'venv'}


def tree(folder, prefix='', depth=0, max_depth=3):
    if depth > max_depth:
        return []
    lines = []
    try:
        entries = sorted(os.listdir(folder), key=str.lower)
    except OSError:
        return lines
    dirs = [e for e in entries if os.path.isdir(os.path.join(folder, e)) and e not in SKIP]
    files = [e for e in entries if os.path.isfile(os.path.join(folder, e))]
    for i, name in enumerate(dirs + files):
        is_dir = name in dirs
        connector = '|-- ' if i < len(dirs + files) - 1 else '`-- '
        lines.append(prefix + connector + name + ('/' if is_dir else ''))
        if is_dir:
            lines.extend(tree(os.path.join(folder, name),
                              prefix + ('|   ' if i < len(dirs + files) - 1 else '    '),
                              depth + 1, max_depth))
    return lines


def main():
    folder = input('Folder (Enter = current): ').strip() or '.'
    depth = input('Max depth (Enter = 3): ').strip()
    depth = int(depth) if depth.isdigit() else 3
    print(os.path.abspath(folder))
    for line in tree(folder, '', 0, depth):
        print(line)


if __name__ == '__main__':
    main()
