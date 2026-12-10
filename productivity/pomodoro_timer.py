#!/usr/bin/env python3
"""One-click: classic 25/5 pomodoro loop in the terminal (Ctrl+C to stop)."""
import time


def ring():
    print('\a', end='', flush=True)


def main():
    work = input('Work minutes (Enter = 25): ').strip()
    work = int(work) if work.isdigit() else 25
    rest = input('Break minutes (Enter = 5): ').strip()
    rest = int(rest) if rest.isdigit() else 5
    round_no = 0
    try:
        while True:
            round_no += 1
            print(f'\n=== Round {round_no}: {work} min FOCUS ===')
            for left in range(work * 60, 0, -30):
                print(f'  {left // 60:>2}:{left % 60:02d} remaining', end='\r', flush=True)
                time.sleep(30)
            ring()
            print(f'\n  Break time! {rest} minutes. Step away from the screen.')
            for left in range(rest * 60, 0, -30):
                print(f'  {left // 60:>2}:{left % 60:02d} remaining', end='\r', flush=True)
                time.sleep(30)
            ring()
            print('\n  Back to work!')
    except KeyboardInterrupt:
        print('\nPomodoro stopped.')


if __name__ == '__main__':
    main()
