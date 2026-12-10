#!/usr/bin/env python3
"""One-click: alert when a program stops running (watchdog loop)."""
import sys
import time

try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    name = input('Process name to watch (e.g. my_server.exe): ').strip()
    if not name:
        sys.exit('No name given.')
    interval = input('Check every N seconds (Enter = 30): ').strip()
    interval = int(interval) if interval.isdigit() else 30
    print(f'Watching for "{name}" every {interval}s. Ctrl+C to stop.')
    was_running = None
    while True:
        running = any(proc.info['name'] and name.lower() in proc.info['name'].lower()
                      for proc in psutil.process_iter(['name']))
        if was_running is True and not running:
            print('\a', time.strftime('%H:%M:%S'), f'ALERT: {name} is NOT running!')
        elif was_running is False and running:
            print(time.strftime('%H:%M:%S'), f'{name} is back up.')
        was_running = running
        try:
            time.sleep(interval)
        except KeyboardInterrupt:
            print('\nWatchdog stopped.')
            return


if __name__ == '__main__':
    main()
