#!/usr/bin/env python3
"""One-click: big terminal clock (Ctrl+C to stop)."""
import sys
import time

DIGITS = {
    '0': ['111', '101', '101', '101', '111'],
    '1': ['010', '110', '010', '010', '111'],
    '2': ['111', '001', '111', '100', '111'],
    '3': ['111', '001', '111', '001', '111'],
    '4': ['101', '101', '111', '001', '001'],
    '5': ['111', '100', '111', '001', '111'],
    '6': ['111', '100', '111', '101', '111'],
    '7': ['111', '001', '010', '010', '010'],
    '8': ['111', '101', '111', '101', '111'],
    '9': ['111', '101', '111', '001', '111'],
    ':': ['0', '1', '0', '1', '0'],
}


def render(text):
    rows = ['' for _ in range(5)]
    for char in text:
        glyph = DIGITS[char]
        for i in range(5):
            rows[i] += ' '.join('#' if bit == '1' else '.' for bit in glyph[i]) + '  '
    return rows


def main():
    print('Ctrl+C to stop.\n')
    try:
        while True:
            now = time.strftime('%H:%M:%S')
            for line in render(now):
                print(line)
            print(time.strftime('%A, %d %B %Y'))
            time.sleep(1)
            print('\033[7A\033[2K\r' * 7, end='')
    except KeyboardInterrupt:
        print('\nClock stopped.')


if __name__ == '__main__':
    main()
