#!/usr/bin/env python3
"""One-click: regex find & replace in a file (with preview)."""
import re
import sys
from pathlib import Path


def main():
    src = Path(input('File: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found.')
    pattern = input('Regex pattern: ').strip()
    if not pattern:
        sys.exit('No pattern given.')
    replacement = input('Replacement (supports \\1 groups): ')
    try:
        compiled = re.compile(pattern)
    except re.error as exc:
        sys.exit(f'Bad regex: {exc}')
    text = src.read_text(encoding='utf-8', errors='ignore')
    matches = compiled.findall(text)
    print(f'\n{len(matches)} matches. Preview of first 5 replacements:')
    for match in matches[:5]:
        shown = match if isinstance(match, str) else match[0]
        print(f'  {shown[:40]} -> {compiled.sub(replacement, shown)[:40]}')
    if input('Apply to file? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    result = compiled.sub(replacement, text)
    out = src.with_name(src.stem + '_regex.txt')
    out.write_text(result, encoding='utf-8')
    print('Saved ->', out)


if __name__ == '__main__':
    main()
