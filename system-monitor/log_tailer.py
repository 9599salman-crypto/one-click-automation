#!/usr/bin/env python3
"""One-click: tail any log file live (like tail -f, Ctrl+C to stop)."""
import os
import sys
import time


def main():
    path = input('Log file: ').strip().strip('"')
    if not os.path.isfile(path):
        sys.exit('File not found: ' + path)
    lines = input('Last N lines to show first (Enter = 10): ').strip()
    lines = int(lines) if lines.isdigit() else 10
    with open(path, encoding='utf-8', errors='ignore') as fh:
        for line in fh.read().splitlines()[-lines:]:
            print(line)
        print('\n--- watching for new lines (Ctrl+C to stop) ---')
        try:
            while True:
                line = fh.readline()
                if line:
                    print(line, end='')
                else:
                    time.sleep(0.5)
        except KeyboardInterrupt:
            print('\nStopped.')


if __name__ == '__main__':
    main()
