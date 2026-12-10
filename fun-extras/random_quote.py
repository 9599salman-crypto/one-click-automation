#!/usr/bin/env python3
"""One-click: a random dev quote (offline list, no network needed)."""
import random

QUOTES = [
    ('Talk is cheap. Show me the code.', 'Linus Torvalds'),
    ('Programs must be written for people to read.', 'Harold Abelson'),
    ('Simplicity is the soul of efficiency.', 'Austin Freeman'),
    ('Make it work, make it right, make it fast.', 'Kent Beck'),
    ('The best code is no code at all.', 'Ashleigh Brilliant (ish)'),
    ('Weeks of coding can save you hours of planning.', 'Unknown'),
    ('There are two hard things in CS: cache invalidation and naming things.', 'Phil Karlton'),
    ('First, solve the problem. Then, write the code.', 'John Johnson'),
    ('Any fool can write code that a computer can understand.', 'Martin Fowler'),
    ('Deleted code is debugged code.', 'Jeff Sickel'),
]


def main():
    quote, author = random.choice(QUOTES)
    print(f'\n  "{quote}"\n      - {author}\n')


if __name__ == '__main__':
    main()
