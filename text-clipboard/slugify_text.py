#!/usr/bin/env python3
"""One-click: turn a title into a URL slug (my-post-title)."""
import re
import unicodedata


def main():
    text = input('Title or text: ').strip()
    if not text:
        print('Nothing entered.')
        return
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode()
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', text.lower()).strip('-')
    print('\nSlug:', slug)


if __name__ == '__main__':
    main()
