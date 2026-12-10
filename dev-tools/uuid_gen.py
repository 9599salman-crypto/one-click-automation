#!/usr/bin/env python3
"""One-click: generate UUIDs in bulk."""
import uuid


def main():
    count = input('How many UUIDs (Enter = 5): ').strip()
    count = int(count) if count.isdigit() else 5
    style = input('Format - raw / upper / braces (Enter = raw): ').strip().lower() or 'raw'
    print()
    for _ in range(count):
        value = str(uuid.uuid4())
        if style.startswith('u'):
            value = value.upper()
        elif style.startswith('b'):
            value = '{' + value + '}'
        print(' ', value)


if __name__ == '__main__':
    main()
