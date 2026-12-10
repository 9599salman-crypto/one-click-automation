#!/usr/bin/env python3
"""One-click: exit with an error if free disk space is below a threshold.

Schedule it daily - non-zero exit code makes task schedulers alert you.
"""
import sys
import shutil


def main():
    root = input('Drive (Enter = C:\\ or /): ').strip() or ('C:\\' if sys.platform == 'win32' else '/')
    threshold_gb = input('Alert below GB (Enter = 10): ').strip()
    threshold_gb = float(threshold_gb) if threshold_gb.replace('.', '', 1).isdigit() else 10.0
    try:
        _total, _used, free = shutil.disk_usage(root)
    except OSError as exc:
        sys.exit(f'Cannot read drive: {exc}')
    free_gb = free / (1024 ** 3)
    print(f'{root} free space: {free_gb:.1f} GB (threshold {threshold_gb} GB)')
    if free_gb < threshold_gb:
        print('ALERT: LOW DISK SPACE - clean temp files or empty the Recycle Bin.')
        sys.exit(1)
    print('OK - enough space.')


if __name__ == '__main__':
    main()
