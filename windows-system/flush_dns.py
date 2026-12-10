#!/usr/bin/env python3
"""One-click: flush the DNS cache (fixes "site not found" after DNS changes)."""
import os
import sys


def main():
    if os.name != 'nt':
        print('This script targets Windows.')
        sys.exit(1)
    os.system('ipconfig /flushdns')
    print('DNS cache flushed.')


if __name__ == '__main__':
    main()
