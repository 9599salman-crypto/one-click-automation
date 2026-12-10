#!/usr/bin/env python3
"""One-click: quick strength check for a password (heuristics, no network)."""
import re
import sys


def main():
    password = input('Password to check: ').strip()
    if not password:
        sys.exit('Nothing entered.')
    score = 0
    notes = []
    if len(password) >= 12:
        score += 2
        notes.append('good length (12+)')
    elif len(password) >= 8:
        score += 1
        notes.append('ok length (8+), longer is better')
    else:
        notes.append('too short (under 8)')
    if re.search(r'[a-z]', password) and re.search(r'[A-Z]', password):
        score += 1
        notes.append('mixed case')
    else:
        notes.append('add upper AND lower case')
    if re.search(r'\d', password):
        score += 1
        notes.append('has digits')
    else:
        notes.append('no digits')
    if re.search(r'[^A-Za-z0-9]', password):
        score += 1
        notes.append('has symbols')
    else:
        notes.append('no symbols')
    if password.lower() in ('password', '12345678', 'qwerty123', 'password1'):
        score = 0
        notes.append('this is a famous weak password!')
    verdict = ('weak', 'weak', 'fair', 'good', 'strong', 'excellent')[min(score, 5)]
    print('\nVerdict:', verdict.upper())
    for note in notes:
        print('  -', note)


if __name__ == '__main__':
    main()
