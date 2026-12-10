#!/usr/bin/env python3
"""One-click: hash any text with common algorithms."""
import hashlib


def main():
    text = input('Text to hash: ')
    data = text.encode('utf-8')
    for name in ('md5', 'sha1', 'sha256', 'sha512'):
        print(f'  {name:<7}: {getattr(hashlib, name)(data).hexdigest()}')


if __name__ == '__main__':
    main()
