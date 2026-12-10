#!/usr/bin/env python3
"""One-click: list programs that auto-start with Windows (Run registry keys)."""
import sys
import winreg

RUN_KEYS = [
    (winreg.HKEY_CURRENT_USER, r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run', 'CurrentUser'),
    (winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run', 'AllUsers'),
]


def main():
    if sys.platform != 'win32':
        print('Windows-only (registry).')
        sys.exit(1)
    print('\nAuto-start programs:\n')
    total = 0
    for hive, path, label in RUN_KEYS:
        try:
            key = winreg.OpenKey(hive, path)
        except OSError:
            continue
        index = 0
        while True:
            try:
                name, value, _ = winreg.EnumValue(key, index)
                print(f'  [{label:<11}] {name:<25} {value}')
                total += 1
                index += 1
            except OSError:
                break
        winreg.CloseKey(key)
    print(f'\nTotal: {total} startup entries')
    print('Tip: use disable_startup_program.py to remove one (HKCU only).')


if __name__ == '__main__':
    main()
