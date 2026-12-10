#!/usr/bin/env python3
"""One-click: show full network adapter information (IP, MAC, DNS, gateway)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    os.system('ipconfig /all')


if __name__ == '__main__':
    main()
