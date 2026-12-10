#!/usr/bin/env python3
"""One-click: open today's journal file with a template (journal/ folder)."""
import os
import subprocess
import sys
from datetime import date
from pathlib import Path


def main():
    journal_dir = Path('journal')
    journal_dir.mkdir(exist_ok=True)
    today = date.today()
    path = journal_dir / f'{today:%Y-%m-%d}.md'
    if not path.exists():
        path.write_text(
            f'# Journal - {today:%A, %d %B %Y}\n\n'
            '## Top 3 priorities\n1. \n2. \n3. \n\n'
            '## Wins\n- \n\n'
            '## Struggles\n- \n', encoding='utf-8')
        print('Created', path)
    else:
        print('Opening existing', path)
    try:
        if os.name == 'nt':
            os.startfile(path)
        elif sys.platform == 'darwin':
            subprocess.Popen(['open', str(path)])
        else:
            subprocess.Popen(['xdg-open', str(path)])
    except OSError:
        print('Edit it with any text editor:', path.resolve())


if __name__ == '__main__':
    main()
