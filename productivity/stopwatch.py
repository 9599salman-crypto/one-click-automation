#!/usr/bin/env python3
"""One-click: simple stopwatch - Enter to lap, Ctrl+C to finish."""
import time


def main():
    print('Stopwatch started. Press Enter to lap, Ctrl+C to stop.')
    start = time.time()
    laps = []
    try:
        while True:
            input()
            elapsed = time.time() - start
            laps.append(elapsed)
            total = f'{int(elapsed // 60)}:{elapsed % 60:04.1f}'
            print(f'  LAP {len(laps):>2} at {total}')
    except KeyboardInterrupt:
        elapsed = time.time() - start
        print(f'\nFinal time: {int(elapsed // 60)}:{elapsed % 60:04.1f} ({len(laps)} laps)')


if __name__ == '__main__':
    main()
