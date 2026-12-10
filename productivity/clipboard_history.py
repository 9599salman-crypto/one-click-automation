#!/usr/bin/env python3
"""One-click: record clipboard history to clipboard_history.txt (Ctrl+C to stop)."""
import sys
import time
from datetime import datetime

try:
    import pyperclip
except ImportError:
    print('Needs pyperclip:  pip install pyperclip')
    sys.exit(1)


def main():
    from pathlib import Path
    out = Path('clipboard_history.txt')
    print('Recording clipboard changes ->', out.resolve(), '(Ctrl+C to stop)')
    seen = pyperclip.paste()
    with open(out, 'a', encoding='utf-8') as fh:
        try:
            while True:
                time.sleep(1.5)
                text = pyperclip.paste()
                if text and text != seen:
                    seen = text
                    fh.write(f'\n--- {datetime.now():%Y-%m-%d %H:%M:%S} ---\n{text}\n')
                    fh.flush()
                    print('  captured', len(text), 'chars')
        except KeyboardInterrupt:
            print('\nStopped.')


if __name__ == '__main__':
    main()
