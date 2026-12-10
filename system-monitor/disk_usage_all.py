#!/usr/bin/env python3
"""One-click: disk space for every mounted drive."""
import sys
try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    print(f'{"Drive":<12}{"Used":>10}{"Total":>10}{"Percent":>9}')
    for part in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(part.mountpoint)
        except (OSError, PermissionError):
            continue
        print(f'{part.mountpoint:<12}{usage.used / (1024**3):>8.1f}G'
              f'{usage.total / (1024**3):>9.1f}G{usage.percent:>8.0f}%')


if __name__ == '__main__':
    main()
