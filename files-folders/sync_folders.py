#!/usr/bin/env python3
"""One-click: one-way sync folder A -> B (copies new/changed files, asks first)."""
import os
import shutil


def main():
    src = input('Source folder: ').strip()
    dst = input('Destination folder: ').strip()
    if not os.path.isdir(src):
        print('Source not found:', src)
        return
    os.makedirs(dst, exist_ok=True)
    todo = []
    for root, dirs, names in os.walk(src):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        rel = os.path.relpath(root, src)
        for name in names:
            s = os.path.join(root, name)
            d = os.path.join(dst, rel, name) if rel != '.' else os.path.join(dst, name)
            if not os.path.exists(d) or os.path.getsize(s) != os.path.getsize(d):
                todo.append((s, d))
    if not todo:
        print('Already in sync.')
        return
    print(f'{len(todo)} files to copy:')
    for s, d in todo[:10]:
        print(f'  {os.path.basename(s)}')
    if len(todo) > 10:
        print(f'  ... and {len(todo) - 10} more')
    if input('Proceed? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    for s, d in todo:
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copy2(s, d)
    print('Synced.')


if __name__ == '__main__':
    main()
