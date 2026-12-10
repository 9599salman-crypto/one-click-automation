#!/usr/bin/env python3
"""One-click: one-screen summary of this machine (OS, CPU, RAM, Python)."""
import os
import platform
import sys

try:
    import psutil
except ImportError:
    psutil = None


def main():
    print('OS        :', platform.system(), platform.release(), platform.version()[:40])
    print('Machine   :', platform.machine(), '-', platform.node())
    print('Python    :', platform.python_version(), f'({sys.executable})')
    if psutil:
        print('CPU cores :', psutil.cpu_count(logical=True), 'logical /',
              psutil.cpu_count(logical=False), 'physical')
        memory = psutil.virtual_memory()
        print(f'RAM       : {memory.total / (1024**3):.1f} GB '
              f'({memory.percent:.0f}% in use right now)')
    else:
        print('(install psutil for CPU/RAM details)')
    print('CPU arch  :', platform.processor()[:60] or 'n/a')
    print('CWD       :', os.getcwd())


if __name__ == '__main__':
    main()
