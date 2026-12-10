#!/usr/bin/env python3
"""One-click: kill a stubborn process by name or PID (asks first)."""
import sys

try:
    import psutil
except ImportError:
    print('Needs psutil:  pip install psutil')
    sys.exit(1)


def main():
    query = input('Process name (e.g. chrome.exe) or PID: ').strip()
    if not query:
        sys.exit('Nothing entered.')
    targets = []
    if query.isdigit():
        try:
            targets.append(psutil.Process(int(query)))
        except psutil.NoSuchProcess:
            sys.exit('No process with that PID.')
    else:
        for proc in psutil.process_iter(['pid', 'name']):
            if query.lower() in (proc.info['name'] or '').lower():
                targets.append(psutil.Process(proc.info['pid']))
    if not targets:
        print('No matching process found.')
        return
    for proc in targets:
        print(f'  pid {proc.pid:<7} {proc.name()[:40]}')
    if input(f'Kill {len(targets)} process(es)? Type YES: ').strip().upper() != 'YES':
        print('Cancelled.')
        return
    killed = 0
    for proc in targets:
        try:
            proc.kill()
            killed += 1
        except (psutil.NoSuchProcess, psutil.AccessDenied) as exc:
            print(f'  could not kill pid {proc.pid}: {exc.__class__.__name__}')
    print(f'Killed {killed} process(es).')


if __name__ == '__main__':
    main()
