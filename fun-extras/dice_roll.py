#!/usr/bin/env python3
"""One-click: roll dice (D&D friendly: 2d20+3 style)."""
import random
import re


def main():
    raw = input('Dice spec like 2d6 or 1d20+3 (Enter = 1d6): ').strip() or '1d6'
    match = re.fullmatch(r'(\d*)d(\d+)([+-]\d+)?', raw.lower().replace(' ', ''))
    if not match:
        print('Format is: NdM[+-K] e.g. 2d6, 1d20+3')
        return
    count = int(match.group(1) or 1)
    sides = int(match.group(2))
    modifier = int(match.group(3) or 0)
    if count > 20 or sides > 1000:
        print('Keep it reasonable (max 20 dice, 1000 sides).')
        return
    rolls = [random.randint(1, sides) for _ in range(count)]
    print('\nRolls:', rolls)
    if count > 1:
        print('Total:', sum(rolls) + modifier, f'(modifier {modifier:+d})' if modifier else '')


if __name__ == '__main__':
    main()
