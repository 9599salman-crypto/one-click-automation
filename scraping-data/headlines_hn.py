#!/usr/bin/env python3
"""One-click: today's Hacker News front page with links."""
import json
import sys
import urllib.request


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'automation-hub'})
    return urllib.request.urlopen(request, timeout=15).read().decode()


def main():
    count = input('How many stories (Enter = 15): ').strip()
    count = int(count) if count.isdigit() else 15
    try:
        ids = json.loads(fetch('https://hacker-news.firebaseio.com/v0/topstories.json'))[:count]
    except OSError:
        sys.exit('Could not reach the Hacker News API.')
    print()
    for rank, story_id in enumerate(ids, 1):
        try:
            story = json.loads(fetch(f'https://hacker-news.firebaseio.com/v0/item/{story_id}.json'))
        except OSError:
            continue
        print(f'{rank:>2}. {story.get("title", "?")[:90]}')
        print(f'    {story.get("url", "(ask hn)")}  [{story.get("score", 0)} pts, {story.get("descendants", 0)} comments]')


if __name__ == '__main__':
    main()
