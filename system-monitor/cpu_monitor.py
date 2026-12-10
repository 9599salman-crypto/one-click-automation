#!/usr/bin/env python3
"""One-click: live CPU usage snapshot (total + top processes)."""
import sys
try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    print('Sampling CPU for 2 seconds...')
    psutil.cpu_percent(interval=2)
    total = psutil.cpu_percent(interval=None)
    per_core = psutil.cpu_percent(interval=None, percpu=True)
    print(f'Total: {total:.0f}%')
    print('Cores:', ' '.join(f'{v:.0f}' for v in per_core))
    print('\nTop processes by CPU right now:')
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    processes.sort(key=lambda item: item['cpu_percent'] or 0, reverse=True)
    for item in processes[:10]:
        print(f"  {item['cpu_percent'] or 0:>5.1f}%  pid {item['pid']:<7} {item['name'][:40]}")


if __name__ == '__main__':
    main()
