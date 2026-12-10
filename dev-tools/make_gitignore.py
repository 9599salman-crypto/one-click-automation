#!/usr/bin/env python3
"""One-click: write a ready-made .gitignore for your project type."""
import sys
from pathlib import Path

TEMPLATES = {
    'python': '__pycache__/\n*.py[cod]\n.venv/\nvenv/\n.env\n*.egg-info/\ndist/\nbuild/\n.pytest_cache/\n.ruff_cache/\n',
    'node': 'node_modules/\ndist/\n.env\n*.log\ncoverage/\n.vite/\n',
    'general': '.env\n*.log\n*.tmp\n.DS_Store\nThumbs.db/\noutput/\n',
}


def main():
    if Path('.gitignore').exists():
        answer = input('.gitignore exists. Overwrite? [y/N]: ').strip().lower()
        if not answer.startswith('y'):
            print('Cancelled.')
            return
    kind = input('Project type - python / node / general (Enter = python): ').strip().lower() or 'python'
    template = TEMPLATES.get(kind, TEMPLATES['python'])
    Path('.gitignore').write_text(template, encoding='utf-8')
    print('Wrote .gitignore for', template and kind)


if __name__ == '__main__':
    main()
