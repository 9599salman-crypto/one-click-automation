#!/usr/bin/env python3
"""One-click: show your public IP address."""
import json
import urllib.request


def main():
    try:
        data = json.load(urllib.request.urlopen('https://api.ipify.org?format=json', timeout=10))
        print('Your public IP:', data['ip'])
    except OSError:
        print('Could not reach the IP service - check your internet.')


if __name__ == '__main__':
    main()
