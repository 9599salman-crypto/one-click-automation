#!/usr/bin/env python3
"""One-click: convert a Markdown file to simple HTML (headings, lists, bold, links)."""
import html
import re
import sys
from pathlib import Path


def convert(md_text):
    out = []
    in_list = False
    for line in md_text.splitlines():
        line = html.escape(line.rstrip())
        if line.startswith('# '):
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f'<h1>{line[2:]}</h1>')
        elif line.startswith('## '):
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f'<h2>{line[3:]}</h2>')
        elif line.startswith('### '):
            if in_list:
                out.append('</ul>')
                in_list = False
            out.append(f'<h3>{line[4:]}</h3>')
        elif line.startswith(('- ', '* ')):
            if not in_list:
                out.append('<ul>')
                in_list = True
            out.append(f'<li>{line[2:]}</li>')
        else:
            if in_list:
                out.append('</ul>')
                in_list = False
            if line.strip():
                out.append(f'<p>{line}</p>')
    if in_list:
        out.append('</ul>')
    body = '\n'.join(out)
    body = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', body)
    body = re.sub(r'\*(.+?)\*', r'<i>\1</i>', body)
    body = re.sub(r'`(.+?)`', r'<code>\1</code>', body)
    body = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', body)
    return body


def main():
    src = Path(input('Markdown file: ').strip().strip('"'))
    if not src.is_file():
        sys.exit('File not found: ' + str(src))
    body = convert(src.read_text(encoding='utf-8'))
    out = src.with_suffix('.html')
    out.write_text('<!doctype html><meta charset="utf-8">\n' + body + '\n', encoding='utf-8')
    print('HTML ->', out)


if __name__ == '__main__':
    main()
