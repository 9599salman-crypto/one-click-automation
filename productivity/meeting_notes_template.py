#!/usr/bin/env python3
"""One-click: create a timestamped meeting notes file with a template."""
from datetime import datetime
from pathlib import Path


def main():
    title = input('Meeting title (Enter = meeting): ').strip() or 'meeting'
    safe = ''.join(c if c.isalnum() else '_' for c in title.lower())
    folder = Path('meetings')
    folder.mkdir(exist_ok=True)
    path = folder / f'{datetime.now():%Y-%m-%d_%H%M}_{safe}.md'
    attendees = input('Attendees (comma separated): ').strip()
    path.write_text(
        f'# {title}\nDate: {datetime.now():%Y-%m-%d %H:%M}\nAttendees: {attendees}\n\n'
        '## Agenda\n- \n\n## Notes\n- \n\n## Decisions\n- \n\n## Action items\n- [ ] owner: task\n',
        encoding='utf-8')
    print('Created', path.resolve())


if __name__ == '__main__':
    main()
