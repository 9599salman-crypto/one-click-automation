#!/usr/bin/env python3
"""One-click: generate a TOTP code from a base32 secret (Google Authenticator style)."""
import base64
import hashlib
import hmac
import secrets
import struct
import sys
import time


def totp(secret_b32, step=30, digits=6):
    key = base64.b32decode(secret_b32 + '=' * (-len(secret_b32) % 8), casefold=True)
    counter = int(time.time()) // step
    message = struct.pack('>Q', counter)
    digest = hmac.new(key, message, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    code_int = (struct.unpack('>I', digest[offset:offset + 4])[0] & 0x7FFFFFFF) % (10 ** digits)
    return str(code_int).zfill(digits)


def main():
    secret = input('Base32 secret (Enter = generate a new one): ').strip()
    if not secret:
        secret = base64.b32encode(secrets.token_bytes(20)).decode()
        print('New secret (store it in your authenticator app):', secret)
    code = totp(secret)
    remaining = 30 - int(time.time()) % 30
    print(f'\nCurrent code: {code}   (valid for {remaining}s more)')


if __name__ == '__main__':
    main()
