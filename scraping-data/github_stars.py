#!/usr/bin/env python3
"""One-click: stats for any GitHub repo (stars, forks, issues, language)."""
import json
import sys
import urllib.request


def main():
    repo = input('owner/repo (Enter = 9599salman-crypto/agentic-os): ').strip() or \
        '9599salman-crypto/agentic-os'
    url = f'https://api.github.com/repos/{repo}'
    request = urllib.request.Request(url, headers={'User-Agent': 'automation-hub'})
    try:
        data = json.load(urllib.request.urlopen(request, timeout=15))
    except OSError:
        sys.exit('Repo not found or rate limited (60 requests/hour without a token).')
    print(f'\n{data["full_name"]}')
    print('  Description:', (data.get('description') or '-')[:80])
    print('  Stars      :', data.get('stargazers_count'))
    print('  Forks      :', data.get('forks_count'))
    print('  Open issues:', data.get('open_issues_count'))
    print('  Language   :', data.get('language'))
    print('  Updated    :', data.get('pushed_at', '')[:10])


if __name__ == '__main__':
    main()
