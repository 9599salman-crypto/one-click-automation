#!/usr/bin/env python3
"""One-click: quick typing speed test (WPM)."""
import random
import time

SENTENCES = [
    'the quick brown fox jumps over the lazy dog',
    'python makes automation simple and fun',
    'practice every day and your speed will grow',
    'small scripts save big chunks of time',
    'one click today saves ten minutes tomorrow',
]


def main():
    target = random.choice(SENTENCES)
    print('Type this exactly (typos count):\n')
    print('   ', target, '\n')
    input('Press Enter, then type the sentence and Enter again...')
    start = time.time()
    typed = input('> ')
    elapsed = time.time() - start
    correct_chars = sum(1 for a, b in zip(typed, target) if a == b)
    accuracy = correct_chars / len(target) * 100 if target else 0
    words = len(target.split())
    wpm = words / (elapsed / 60) if elapsed > 0 else 0
    print(f'\nTime: {elapsed:.1f}s   Speed: {wpm:.0f} WPM   Accuracy: {accuracy:.0f}%')


if __name__ == '__main__':
    main()
