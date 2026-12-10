#!/usr/bin/env python3
"""One-click: watch a folder and print new/changed/deleted files (Ctrl+C to stop)."""
import os
import sys
import time


def snapshot(folder):
    state = {}
    for root, _dirs, names in os.walk(folder):
        for name in names:
            full = os.path.join(root, name)
            try:
                state[full] = os.path.getmtime(full)
            except OSError:
                pass
    return state


def main():
    folder = input('Folder to watch (Enter = current): ').strip() or '.'
    interval = input('Seconds between checks (Enter = 2): ').strip()
    interval = float(interval) if interval.replace('.', '', 1).isdigit() else 2.0
    print(f'Watching {os.path.abspath(folder)} every {interval}s (Ctrl+C to stop)...')
    before = snapshot(folder)
    try:
        while True:
            time.sleep(interval)
            after = snapshot(folder)
            for path, mtime in after.items():
                if path not in before:
                    print(f'  NEW     {path}')
                elif before[path] != mtime:
                    print(f'  CHANGED {path}')
            for path in before:
                if path not in after:
                    print(f'  GONE    {path}')
            before = after
    except KeyboardInterrupt:
        print('\nStopped watching.')


if __name__ == '__main__':
    main()
