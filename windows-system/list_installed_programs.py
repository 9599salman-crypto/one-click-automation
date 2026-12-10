#!/usr/bin/env python3
"""One-click: list installed programs from the registry uninstall keys."""
import sys
import winreg

UNINSTALL = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall'
VIEWS = [(winreg.KEY_WOW64_64KEY, '64-bit'), (winreg.KEY_WOW64_32KEY, '32-bit')]


def main():
    if sys.platform != 'win32':
        print('Windows-only (registry).')
        sys.exit(1)
    programs = {}
    for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
        for access, label in VIEWS:
            try:
                root = winreg.OpenKey(hive, UNINSTALL, 0, winreg.KEY_READ | access)
            except OSError:
                continue
            i = 0
            while True:
                try:
                    sub = winreg.EnumKey(root, i)
                    i += 1
                except OSError:
                    break
                try:
                    key = winreg.OpenKey(root, sub)
                    name, _t, _f = winreg.QueryValueEx(key, 'DisplayName')
                    version = ''
                    try:
                        version = winreg.QueryValueEx(key, 'DisplayVersion')[0]
                    except OSError:
                        pass
                    if name:
                        programs[name] = version
                    winreg.CloseKey(key)
                except OSError:
                    pass
            winreg.CloseKey(root)
    print(f'\n{len(programs)} installed programs:\n')
    for name in sorted(programs, key=str.lower):
        print(f'  {name:<45} {programs[name]}')
    print('\nUninstall any of them from Settings > Apps.')


if __name__ == '__main__':
    main()
