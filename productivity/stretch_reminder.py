#!/usr/bin/env python3
"""One-click: remind you to stretch every N minutes (Ctrl+C to stop)."""
import os
import time


def popup(message):
    if os.name == 'nt':
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, message, 'Stretch break', 0x40)
    else:
        print('\a\a' + message)


def main():
    minutes = input('Every how many minutes (Enter = 45): ').strip()
    minutes = float(minutes) if minutes.replace('.', '', 1).isdigit() else 45.0
    print(f'Stretch reminders every {minutes:.0f} min. Ctrl+C to stop.')
    while True:
        try:
            time.sleep(minutes * 60)
        except KeyboardInterrupt:
            print('\nReminders stopped.')
            return
        popup('Stand up and stretch for 2 minutes. Your spine says thanks.')


if __name__ == '__main__':
    main()
