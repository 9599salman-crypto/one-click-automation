#!/usr/bin/env python3
"""One-click: start/stop a work timer that logs sessions to worklog.csv."""
import csv
import sys
import time
from pathlib import Path

LOG = Path('worklog.csv')


def main():
    if not LOG.exists():
        with open(LOG, 'w', encoding='utf-8', newline='') as fh:
            csv.writer(fh).writerow(['start', 'end', 'minutes', 'task'])
    action = input('start / stop (Enter = start): ').strip().lower() or 'start'
    if action == 'start':
        task = input('What are you working on? ').strip() or 'general'
        start = time.time()
        stamp = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(start))
        Path('.work_timer_start').write_text(f'{start}\n{task}', encoding='utf-8')
        print(f'Timer started at {stamp}. Run this script again and choose stop.')
        return
    marker = Path('.work_timer_start')
    if not marker.exists():
        sys.exit('No timer running - start one first.')
    start_text = marker.read_text(encoding='utf-8').splitlines()
    start, task = float(start_text[0]), (start_text[1] if len(start_text) > 1 else 'general')
    end = time.time()
    minutes = (end - start) / 60
    with open(LOG, 'a', encoding='utf-8', newline='') as fh:
        csv.writer(fh).writerow([
            time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(start)),
            time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(end)),
            f'{minutes:.1f}', task])
    marker.unlink()
    print(f'Session saved: {minutes:.1f} minutes on "{task}".')
    print('Log file:', LOG.resolve())


if __name__ == '__main__':
    main()
