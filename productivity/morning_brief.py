#!/usr/bin/env python3
"""One-click: morning brief - date, weather, and top Hacker News stories."""
import json
import sys
import time
import urllib.request


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'automation-hub'})
    return urllib.request.urlopen(request, timeout=15).read().decode()


def main():
    print('=== MORNING BRIEF ===')
    print(time.strftime('%A, %d %B %Y - %H:%M\n'))
    try:
        weather = fetch('https://wttr.in/?format=3')
        print('Weather:', weather)
    except OSError:
        print('Weather: (unavailable)')
    try:
        ids = json.loads(fetch('https://hacker-news.firebaseio.com/v0/topstories.json'))[:8]
        print('\nTop on Hacker News:')
        for i, story_id in enumerate(ids, 1):
            story = json.loads(fetch(f'https://hacker-news.firebaseio.com/v0/item/{story_id}.json'))
            print(f'  {i}. {story.get("title", "?")[:80]}')
            print(f'     {story.get("url", "")}')
    except OSError:
        print('(Hacker News unavailable right now)')


if __name__ == '__main__':
    main()
