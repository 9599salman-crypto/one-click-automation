#!/usr/bin/env python3
"""One-click: drink-water reminder every N minutes (Ctrl+C to stop)."""
import os
import time


def popup(message):
    if os.name == 'nt':
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, message, 'Hydration', 0x40)
    else:
        print('\a\a' + message)


def main():
    minutes = input('Every how many minutes (Enter = 60): ').strip()
    minutes = float(minutes) if minutes.replace('.', '', 1).isdigit() else 60.0
    glasses = input('Glasses done today: ').strip()
    glasses = int(glasses) if glasses.isdigit() else 0
    print(f'Water reminders every {minutes:.0f} min. Ctrl+C to stop.')
    while True:
        try:
            time.sleep(minutes * 60)
        except KeyboardInterrupt:
            print('\nReminders stopped.')
            return
        glasses += 1
        popup(f'Grab some water! That is roughly glass #{glasses} today.')


if __name__ == '__main__':
    main()
