#!/usr/bin/env python3
"""One-click: restart Windows Explorer (fixes frozen taskbar/desktop without reboot)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    print('Killing explorer.exe...')
    os.system('taskkill /f /im explorer.exe >nul 2>&1')
    os.system('start explorer.exe')
    print('Explorer restarted. Taskbar should be back.')


if __name__ == '__main__':
    main()
