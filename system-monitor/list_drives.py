#!/usr/bin/env python3
"""One-click: list all mounted drives/partitions with filesystem types."""
import sys
try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    for part in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(part.mountpoint)
            free = usage.free / (1024**3)
            print(f'{part.mountpoint:<15} {part.fstype or "?":<10} '
                  f'free {free:8.1f} GB  {part.opts[:40]}')
        except (OSError, PermissionError):
            print(f'{part.mountpoint:<15} (not readable)')


if __name__ == '__main__':
    main()
