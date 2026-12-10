#!/usr/bin/env python3
"""One-click: generate strong random passwords."""
import secrets
import string


def main():
    length = input('Length (Enter = 20): ').strip()
    length = int(length) if length.isdigit() and int(length) >= 8 else 20
    count = input('How many (Enter = 3): ').strip()
    count = int(count) if count.isdigit() else 3
    alphabet = string.ascii_letters + string.digits + '!@#$%^&*()-_=+[]{};:,.?'
    print()
    for _ in range(count):
        print('  ', ''.join(secrets.choice(alphabet) for _ in range(length)))
    print('\nGenerated with the secrets module (cryptographically random).')


if __name__ == '__main__':
    main()
