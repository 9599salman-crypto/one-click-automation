#!/usr/bin/env python3
"""One-click: pick random winner(s) from a list you paste."""
import random


def main():
    print('Paste options, one per line. Empty line to finish:')
    options = []
    while True:
        line = input().strip()
        if not line:
            break
        options.append(line)
    if len(options) < 2:
        print('Need at least 2 options.')
        return
    winners = input('How many winners (Enter = 1): ').strip()
    winners = int(winners) if winners.isdigit() else 1
    winners = min(winners, len(options))
    picked = random.sample(options, winners)
    print('\nWinner(s):')
    for pick in picked:
        print('  >>', pick)


if __name__ == '__main__':
    main()
