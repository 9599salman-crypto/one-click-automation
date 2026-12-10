#!/usr/bin/env python3
"""One-click: how long the machine has been running + boot time."""
import platform
import time

try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    boot = psutil.boot_time()
    uptime = time.time() - boot
    days, rest = divmod(int(uptime), 86400)
    hours, minutes = rest // 3600, rest % 3600 // 60
    print('System :', platform.system(), platform.release())
    print('Machine:', platform.node())
    print('Boot   :', time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(boot)))
    print(f'Uptime : {days}d {hours}h {minutes}m')
    if days >= 7:
        print('\nRunning for over a week - a restart might speed things up.')


if __name__ == '__main__':
    main()
