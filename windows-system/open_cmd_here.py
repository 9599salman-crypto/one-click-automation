#!/usr/bin/env python3
"""One-click: open a Command Prompt in the current folder."""
import os
import subprocess


def main():
    print('Opening cmd in:', os.getcwd())
    subprocess.Popen(['cmd', '/c', 'start', 'cmd', '/k'],
                     cwd=os.getcwd(), shell=False)


if __name__ == '__main__':
    main()
