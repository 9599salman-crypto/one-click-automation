#!/usr/bin/env python3
"""One-click: open your Startup folder (drop shortcuts here to auto-launch)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('Windows-only.')
        sys.exit(1)
    os.startfile('shell:startup')
    print('Startup folder opened. Shortcuts here launch at login.')


if __name__ == '__main__':
    main()
