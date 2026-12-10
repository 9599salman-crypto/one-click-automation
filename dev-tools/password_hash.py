#!/usr/bin/env python3
"""One-click: hash a password with SHA-256 (and salted variant)."""
import hashlib
import secrets


def main():
    password = input('Password to hash: ').strip()
    if not password:
        print('Nothing entered.')
        return
    digest = hashlib.sha256(password.encode()).hexdigest()
    salt = secrets.token_hex(16)
    salted = hashlib.sha256((salt + password).encode()).hexdigest()
    print('\nplain SHA-256 :', digest)
    print('\nsalted (better):')
    print('  salt :', salt)
    print('  hash :', salted)
    print('\nNote: for real apps use bcrypt/argon2 - this is for quick checks.')


if __name__ == '__main__':
    main()
