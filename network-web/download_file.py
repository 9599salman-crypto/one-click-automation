#!/usr/bin/env python3
"""One-click: download a file with a progress readout."""
import os
import sys
import urllib.request


def progress(blocks, block_size, total):
    done = blocks * block_size
    if total > 0:
        pct = min(100, done * 100 // total)
        print(f'\r  {done / (1024 * 1024):8.1f} / {total / (1024 * 1024):.1f} MB  ({pct}%)',
              end='', flush=True)


def main():
    url = input('File URL: ').strip()
    if not url:
        sys.exit('No URL given.')
    name = os.path.basename(url.split('?')[0]) or 'download.bin'
    print(f'Saving as {name}')
    try:
        urllib.request.urlretrieve(url, name, reporthook=progress)
    except OSError as exc:
        sys.exit(f'Download failed: {exc}')
    size = os.path.getsize(name) / (1024 * 1024)
    print(f'\nDone -> {os.path.abspath(name)} ({size:.1f} MB)')


if __name__ == '__main__':
    main()
