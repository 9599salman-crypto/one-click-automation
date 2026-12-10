#!/usr/bin/env python3
"""One-click: generate API-style random tokens (url-safe)."""
import secrets


def main():
    count = input('How many tokens (Enter = 3): ').strip()
    count = int(count) if count.isdigit() else 3
    length = input('Bytes of entropy (Enter = 32): ').strip()
    length = int(length) if length.isdigit() and length >= 16 else 32
    print()
    for _ in range(count):
        print('  ', secrets.token_urlsafe(length))


if __name__ == '__main__':
    main()
