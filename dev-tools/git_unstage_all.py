#!/usr/bin/env python3
"""One-click: unstage everything (git reset) - staged files stay on disk."""
import subprocess


def main():
    result = subprocess.run(['git', 'reset'], capture_output=True, text=True)
    print('All staged changes unstaged.' if result.returncode == 0
          else 'Not a git repository or git error.')


if __name__ == '__main__':
    main()
