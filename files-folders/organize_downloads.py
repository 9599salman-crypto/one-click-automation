#!/usr/bin/env python3
"""One-click: organize a folder (Downloads by default) into type subfolders."""
import os
import shutil
import sys

MAP = {
    'Images': ('.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.ico'),
    'Documents': ('.pdf', '.docx', '.doc', '.txt', '.md', '.pptx', '.xlsx', '.csv', '.rtf'),
    'Installers': ('.exe', '.msi', '.bat', '.apk'),
    'Archives': ('.zip', '.rar', '.7z', '.tar', '.gz'),
    'Audio': ('.mp3', '.wav', '.flac', '.m4a', '.ogg'),
    'Video': ('.mp4', '.mkv', '.mov', '.avi', '.webm'),
    'Code': ('.py', '.js', '.html', '.css', '.json', '.xml', '.ipynb'),
}


def main():
    folder = input('Folder to organize (Enter = Downloads): ').strip() or \
        os.path.join(os.path.expanduser('~'), 'Downloads')
    if not os.path.isdir(folder):
        print('Folder not found:', folder)
        sys.exit(1)
    moves = []
    for name in os.listdir(folder):
        full = os.path.join(folder, name)
        if not os.path.isfile(full):
            continue
        ext = os.path.splitext(name)[1].lower()
        target = next((cat for cat, exts in MAP.items() if ext in exts), 'Other')
        moves.append((full, os.path.join(folder, target, name)))
    if not moves:
        print('Nothing to organize - no loose files found.')
        return
    print(f'\n{len(moves)} files will be moved:')
    for src, dst in moves[:15]:
        print(f'  {os.path.basename(src)}  ->  {os.path.basename(os.path.dirname(dst))}/')
    if len(moves) > 15:
        print(f'  ... and {len(moves) - 15} more')
    answer = input('\nProceed? Type YES: ').strip().upper()
    if answer != 'YES':
        print('Cancelled.')
        return
    done = 0
    for src, dst in moves:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        target = dst
        base, ext = os.path.splitext(dst)
        n = 1
        while os.path.exists(target):
            target = f'{base}_{n}{ext}'
            n += 1
        shutil.move(src, target)
        done += 1
    print(f'Organized {done} files.')


if __name__ == '__main__':
    main()
