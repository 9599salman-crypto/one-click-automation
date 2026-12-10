#!/usr/bin/env python3
"""One-click: quick REST API test - GET/POST with headers and JSON body."""
import json
import sys

try:
    import requests
except ImportError:
    print('Needs requests:  pip install requests')
    sys.exit(1)


def main():
    url = input('URL: ').strip()
    if not url:
        sys.exit('No URL given.')
    method = input('Method GET/POST/PUT/DELETE (Enter = GET): ').strip().upper() or 'GET'
    headers = {}
    raw_headers = input('Headers (key=value, comma separated - Enter = none): ').strip()
    for part in raw_headers.split(','):
        if '=' in part:
            k, _, v = part.partition('=')
            headers[k.strip()] = v.strip()
    body = None
    if method in ('POST', 'PUT', 'PATCH'):
        raw_body = input('JSON body (Enter = none): ').strip()
        if raw_body:
            try:
                body = json.loads(raw_body)
            except json.JSONDecodeError:
                sys.exit('Body is not valid JSON.')
    print(f'\n{method} {url}\n')
    result = requests.request(method, url, headers=headers, json=body, timeout=30)
    print('Status:', result.status_code, result.reason)
    print('Time  : %.2f s' % result.elapsed.total_seconds())
    content_type = result.headers.get('content-type', '')
    if 'json' in content_type:
        print(json.dumps(result.json(), indent=2, ensure_ascii=False)[:2000])
    else:
        print(result.text[:800])


if __name__ == '__main__':
    main()
