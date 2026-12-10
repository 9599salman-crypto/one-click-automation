#!/usr/bin/env python3
"""One-click: download a video via yt-dlp (installs nothing automatically)."""
import shutil
import subprocess
import sys


def main():
    if shutil.which('yt-dlp') is None:
        print('yt-dlp is not installed. Install it first:')
        print('  pip install yt-dlp')
        sys.exit(1)
    url = input('Video URL: ').strip()
    if not url:
        sys.exit('No URL given.')
    quality = input('Quality - best / 1080 / audio (Enter = best): ').strip().lower() or 'best'
    if quality == 'audio':
        cmd = ['yt-dlp', '-x', '--audio-format', 'mp3', url]
    elif quality.isdigit():
        cmd = ['yt-dlp', '-f', f'bestvideo[height<={quality}]+bestaudio/best', url]
    else:
        cmd = ['yt-dlp', url]
    result = subprocess.run(cmd)
    print('Finished.' if result.returncode == 0 else 'yt-dlp reported an error - check the URL.')


if __name__ == '__main__':
    main()
