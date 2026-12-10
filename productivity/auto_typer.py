#!/usr/bin/env python3
"""One-click: auto-type a text with a delay (great for slow web forms).

Needs pyautogui. You get 5 seconds to click into the target field.
"""
import sys
import time

try:
    import pyautogui
except ImportError:
    print('Needs pyautogui:  pip install pyautogui')
    sys.exit(1)


def main():
    text = input('Text to type: ')
    if not text:
        sys.exit('Nothing to type.')
    interval = input('Delay per character in seconds (Enter = 0.03): ').strip()
    interval = float(interval) if interval.replace('.', '', 1).isdigit() else 0.03
    print('Click into the target field - typing starts in 5 seconds...')
    time.sleep(5)
    pyautogui.typewrite(text, interval=interval)
    print('Done.')


if __name__ == '__main__':
    main()
