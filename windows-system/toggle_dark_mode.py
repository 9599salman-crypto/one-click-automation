#!/usr/bin/env python3
"""One-click: toggle Windows dark/light mode for apps (registry switch)."""
import sys
import winreg

KEY_PATH = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Themes\Personalize'
VALUE = 'AppsUseLightTheme'


def main():
    if sys.platform != 'win32':
        print('Windows-only (registry).')
        sys.exit(1)
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, KEY_PATH, 0, winreg.KEY_ALL_ACCESS)
    current, _ = winreg.QueryValueEx(key, VALUE)
    new_mode = 'light' if current == 0 else 'dark'
    confirm = input(f'Switch apps to {new_mode} mode? [Y/n]: ').strip().lower()
    if confirm in ('n', 'no'):
        print('Cancelled.')
        return
    winreg.SetValueEx(key, VALUE, 0, winreg.REG_DWORD, 0 if current == 1 else 1)
    winreg.CloseKey(key)
    print(f'Done - apps now use {new_mode} mode. Some apps update instantly, others after restart.')


if __name__ == '__main__':
    main()
