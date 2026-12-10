#!/usr/bin/env python3
"""One-click: append a timestamped note to notes.md (your scratch pad)."""
from datetime import datetime
from pathlib import Path


def main():
    note = input('Note: ').strip()
    if not note:
        print('Empty note - nothing saved.')
        return
    notes = Path('notes.md')
    with open(notes, 'a', encoding='utf-8') as fh:
        fh.write(f'- {datetime.now():%Y-%m-%d %H:%M} - {note}\n')
    print('Saved to', notes.resolve())


if __name__ == '__main__':
    main()
