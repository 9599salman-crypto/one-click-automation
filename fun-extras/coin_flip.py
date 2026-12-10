#!/usr/bin/env python3
"""One-click: flip one or many coins and show the streak stats."""
import random


def main():
    count = input('How many flips (Enter = 10): ').strip()
    count = int(count) if count.isdigit() else 10
    results = [random.choice(['H', 'T']) for _ in range(count)]
    print('\n', ' '.join(results))
    heads = results.count('H')
    print(f'Heads: {heads}  Tails: {count - heads}  ({heads * 100 // count}% heads)')
    best = run = 1
    for i in range(1, count):
        run = run + 1 if results[i] == results[i - 1] else 1
        best = max(best, run)
    print('Longest streak:', best)


if __name__ == '__main__':
    main()
