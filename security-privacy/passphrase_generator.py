#!/usr/bin/env python3
"""One-click: generate memorable passphrases (word-word-word-number)."""
import secrets

WORDS = ('anchor basil cedar dawn ember fjord garnet harbor ivory jasper '
         'kite lagoon maple nomad orbit pixel quartz ripple summit tulip '
         'umbra violet willow xenon yarn zephyr brass cloud delta eagle').split()


def main():
    words = input('Words per phrase (Enter = 4): ').strip()
    words = int(words) if words.isdigit() and words >= 3 else 4
    count = input('How many (Enter = 3): ').strip()
    count = int(count) if count.isdigit() else 3
    print()
    for _ in range(count):
        parts = [secrets.choice(WORDS) for _ in range(words)]
        number = secrets.randbelow(90) + 10
        print('  ', '-'.join(parts) + str(number))


if __name__ == '__main__':
    main()
