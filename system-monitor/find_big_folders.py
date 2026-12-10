#!/usr/bin/env python3
"""One-click: show the biggest folders under a path (top 20)."""
import os
import sys


def folder_size(path):
    total = 0
    for root, _dirs, names in os.walk(path):
        for name in names:
            try:
                total += os.path.getsize(os.path.join(root, name))
            except OSError:
                pass
    return total


def main():
    folder = input('Parent folder (Enter = current): ').strip() or '.'
    results = []
    for name in os.listdir(folder):
        full = os.path.join(folder, name)
        if os.path.isdir(full):
            print(f'  measuring {name} ...', end='\r', flush=True)
            results.append((folder_size(full), name))
    results.sort(reverse=True)
    print('\nTop 20 biggest folders:\n')
    for size, name in results[:20]:
        print(f'  {size / (1024 ** 3):8.2f} GB  {name}')


if __name__ == '__main__':
    main()
