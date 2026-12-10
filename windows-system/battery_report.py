#!/usr/bin/env python3
"""One-click: generate the detailed Windows battery health report and open it."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    import subprocess
    out = os.path.abspath('battery-report.html')
    subprocess.run(['powercfg', '/batteryreport', '/output', out])
    if os.path.exists(out):
        print('Report written to', out)
        os.startfile(out)
    else:
        print('Report not generated (try running as Administrator).')


if __name__ == '__main__':
    main()
