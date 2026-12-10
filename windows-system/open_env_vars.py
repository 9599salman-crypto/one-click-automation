#!/usr/bin/env python3
"""One-click: open the Edit Environment Variables panel."""
import os
import subprocess
import sys


def main():
    if os.name != 'nt':
        print('Windows-only.')
        sys.exit(1)
    subprocess.Popen(['rundll32.exe', 'sysdm.cpl,EditEnvironmentVariables'])
    print('Environment variables editor opened.')


if __name__ == '__main__':
    main()
