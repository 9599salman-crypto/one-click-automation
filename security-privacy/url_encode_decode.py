#!/usr/bin/env python3
"""One-click: URL-encode or decode a string."""
import urllib.parse


def main():
    mode = input('encode / decode (Enter = encode): ').strip().lower() or 'encode'
    text = input('Text/URL: ')
    if mode.startswith('enc'):
        print(urllib.parse.quote(text, safe=''))
    else:
        print(urllib.parse.unquote(text))


if __name__ == '__main__':
    main()
