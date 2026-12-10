#!/usr/bin/env python3
"""One-click: check if a password appeared in known breaches (k-anonymity).

Only the first 5 characters of the SHA-1 hash leave your machine.
"""
import hashlib
import sys
import urllib.request


def main():
    password = input('Password to check: ').strip()
    if not password:
        sys.exit('Nothing entered.')
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    url = f'https://api.pwnedpasswords.com/range/{prefix}'
    try:
        data = urllib.request.urlopen(url, timeout=15).read().decode()
    except OSError as exc:
        sys.exit(f'Lookup failed: {exc}')
    count = 0
    for line in data.splitlines():
        if line.split(':')[0] == suffix:
            count = int(line.split(':')[1])
            break
    if count:
        print(f'\nFOUND in {count:,} breaches - never use this password anywhere.')
    else:
        print('\nNot found in any known breach list (good).')


if __name__ == '__main__':
    main()
