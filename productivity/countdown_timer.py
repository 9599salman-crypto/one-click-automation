#!/usr/bin/env python3
"""One-click: countdown timer with a beep at zero (formats: 90 or 5:00)."""
import time


def main():
    raw = input('Countdown (e.g. 10:00 or 600): ').strip()
    if ':' in raw:
        minutes, _, seconds = raw.partition(':')
        total = int(minutes or 0) * 60 + int(seconds or 0)
    elif raw.isdigit():
        total = int(raw)
    else:
        total = 300
    print(f'Timer: {total // 60}:{total % 60:02d} - press Ctrl+C to cancel')
    try:
        while total > 0:
            print(f'  {total // 60:>2}:{total % 60:02d}', end='\r', flush=True)
            time.sleep(1)
            total -= 1
        print('\a\n  TIME IS UP!')
    except KeyboardInterrupt:
        print('\nTimer cancelled.')


if __name__ == '__main__':
    main()
