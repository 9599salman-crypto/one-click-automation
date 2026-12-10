#!/usr/bin/env python3
"""One-click: scan a project for accidentally committed secrets/keys."""
import os
import re
import sys

PATTERNS = [
    (r'(?i)(api[_-]?key|secret|token|passwd|password)\s*[=:]\s*[\'"][^\'"]{8,}[\'"]', 'credential assignment'),
    (r'AKIA[0-9A-Z]{16}', 'AWS access key'),
    (r'sk-[A-Za-z0-9]{20,}', 'OpenAI-style key'),
    (r'ghp_[A-Za-z0-9]{30,}', 'GitHub token'),
    (r'-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----', 'private key block'),
    (r'xox[baprs]-[A-Za-z0-9\-]{10,}', 'Slack token'),
]
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.venv', 'venv'}


def main():
    folder = input('Project folder (Enter = current): ').strip() or '.'
    hits = 0
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            path = os.path.join(root, name)
            try:
                with open(path, encoding='utf-8', errors='ignore') as fh:
                    for i, line in enumerate(fh, 1):
                        for pattern, label in PATTERNS:
                            if re.search(pattern, line):
                                hits += 1
                                print(f'{path}:{i}: [{label}] {line.strip()[:70]}')
            except OSError:
                pass
    print(f'\n{hits} potential secrets found.' + ('  Move them to .env and rotate keys!' if hits else ''))


if __name__ == '__main__':
    main()
