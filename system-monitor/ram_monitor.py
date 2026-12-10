#!/usr/bin/env python3
"""One-click: memory usage snapshot (RAM + swap + top consumers)."""
import sys
try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()
    used_gb = memory.used / (1024 ** 3)
    total_gb = memory.total / (1024 ** 3)
    print(f'RAM : {used_gb:.1f} / {total_gb:.1f} GB ({memory.percent:.0f}%)')
    print(f'Swap: {swap.used / (1024 ** 3):.1f} / {swap.total / (1024 ** 3):.1f} GB ({swap.percent:.0f}%)')
    bar = '#' * int(memory.percent / 4)
    print('     [' + bar + ']')
    if memory.percent > 90:
        print('\nWARNING: memory is nearly full. Top consumers:')
        processes = sorted(psutil.process_iter(['name', 'memory_percent']),
                           key=lambda p: p.info['memory_percent'] or 0, reverse=True)
        for proc in processes[:8]:
            print(f"  {proc.info['memory_percent'] or 0:>5.1f}%  {proc.info['name'][:40]}")


if __name__ == '__main__':
    main()
