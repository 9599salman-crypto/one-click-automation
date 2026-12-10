#!/usr/bin/env python3
"""One-click: watch a folder's size grow in real time (downloads, logs)."""
import os
import sys
import time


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
    folder = input('Folder to watch (Enter = current): ').strip() or '.'
    print('Ctrl+C to stop.\n')
    try:
        while True:
            size = folder_size(folder)
            print(f'\r  {size / (1024 * 1024):10.1f} MB  {time.strftime("%H:%M:%S")}',
                  end='', flush=True)
            time.sleep(2)
    except KeyboardInterrupt:
        print('\nStopped.')


if __name__ == '__main__':
    main()
