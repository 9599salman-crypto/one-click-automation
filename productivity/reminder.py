#!/usr/bin/env python3
"""One-click: remind me in N minutes (beep + popup on Windows, terminal elsewhere)."""
import os
import sys
import time


def notify(message):
    if os.name == 'nt':
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, message, 'Reminder', 0x40)
    else:
        print('\a' * 3)
        print(message)


def main():
    minutes = input('Minutes from now (Enter = 10): ').strip()
    minutes = float(minutes) if minutes.replace('.', '', 1).isdigit() else 10.0
    message = input('Reminder text (Enter = Time is up!): ').strip() or 'Time is up!'
    print(f'Reminder set for {minutes:.0f} min from now ({time.strftime("%H:%M")}). Close window = cancel.')
    try:
        time.sleep(minutes * 60)
    except KeyboardInterrupt:
        print('\nReminder cancelled.')
        return
    notify(message)


if __name__ == '__main__':
    main()
