#!/usr/bin/env python3
"""One-click: remove one auto-start entry from your user Run key (asks first)."""
import sys
import winreg

RUN_PATH = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run'


def main():
    if sys.platform != 'win32':
        print('Windows-only (registry).')
        sys.exit(1)
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_PATH, 0, winreg.KEY_ALL_ACCESS)
    entries = []
    index = 0
    while True:
        try:
            name, value, _ = winreg.EnumValue(key, index)
            entries.append((name, value))
            index += 1
        except OSError:
            break
    winreg.CloseKey(key)
    if not entries:
        print('No user startup entries found.')
        return
    print('\nYour startup entries:')
    for i, (name, value) in enumerate(entries, 1):
        print(f'  {i}. {name:<25} {value}')
    pick = input('\nNumber to disable (Enter = cancel): ').strip()
    if not pick.isdigit() or not (1 <= int(pick) <= len(entries)):
        print('Cancelled.')
        return
    name = entries[int(pick) - 1][0]
    confirm = input(f'Delete startup entry "{name}"? Type YES: ').strip().upper()
    if confirm != 'YES':
        print('Cancelled.')
        return
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_PATH, 0, winreg.KEY_SET_VALUE)
    winreg.DeleteValue(key, name)
    winreg.CloseKey(key)
    print(f'"{name}" will no longer auto-start.')


if __name__ == '__main__':
    main()
