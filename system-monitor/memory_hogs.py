#!/usr/bin/env python3
"""One-click: top 15 processes by RAM usage."""
import sys
try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            rss = proc.info['memory_info'].rss
            processes.append((rss, proc.info['pid'], proc.info['name']))
        except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
            pass
    processes.sort(reverse=True)
    print(f'{"MB":>8}  {"PID":>7}  NAME')
    for rss, pid, name in processes[:15]:
        print(f'{rss / (1024**2):>8.0f}  {pid:>7}  {name[:45]}')


if __name__ == '__main__':
    main()
