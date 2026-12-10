#!/usr/bin/env python3
"""One-click: live network traffic counter (download/upload per second)."""
import sys
import time

try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    print('Network traffic - Ctrl+C to stop.\n')
    before = psutil.net_io_counters()
    try:
        while True:
            time.sleep(2)
            after = psutil.net_io_counters()
            down = (after.bytes_recv - before.bytes_recv) / 2 / 1024
            up = (after.bytes_sent - before.bytes_sent) / 2 / 1024
            print(f'  down {down:9.1f} KB/s   up {up:9.1f} KB/s   '
                  f'(total {after.bytes_recv / (1024**3):.1f} GB received)')
            before = after
    except KeyboardInterrupt:
        print('\nStopped.')


if __name__ == '__main__':
    main()
