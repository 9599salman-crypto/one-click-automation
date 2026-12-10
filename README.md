<div align="center">

# One-Click Automation Hub

**Run one script. Save ten minutes. Every day.**

270+ ready-to-run Python scripts that automate the boring system steps -
Chrome profiles, Windows tools, file cleanups, media jobs, PDF/Excel work,
developer chores and more. No frameworks. No accounts. Just `python script.py`.

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![Scripts](https://img.shields.io/badge/scripts-270%2B%20(wave%201)-orange)](#categories)
[![Platform](https://img.shields.io/badge/platform-Windows%20first-lightgrey)](#platform-notes)

</div>

---

## What is this?

A toolbox for people who repeat the same computer steps every day:

- Open **all your existing Chrome profiles** at once - one window per work context.
- Launch any Windows tool with one command instead of digging through menus.
- Clean temp files, organize Downloads, dedupe folders, back up in one zip.
- Merge PDFs, convert images, build GIFs, extract Excel data - in seconds.
- Ship repo hygiene: pull all repos, count TODOs, format JSON, share files over LAN.

Every script is **self-contained** (copy one file anywhere and it still works),
**stdlib-first** (works with zero pip installs), and **one-click by default**
(no arguments required - it asks if it needs input).

## Quickstart

```bash
git clone https://github.com/9599salman-crypto/one-click-automation.git
cd one-click-automation
python run.py            # interactive menu of every script
```

Or run any script directly:

```bash
python chrome-browser/chrome_open_all_profiles.py
python windows-system/clear_temp_files.py
python files-folders/organize_downloads.py
```

Optional extras (only for scripts that need them - each script tells you what to install):

```bash
pip install -r requirements.txt
```

## The Chrome profile launcher (the killer feature)

Do you keep separate Chrome profiles for work, personal, banking, shopping and
side projects? These scripts make them one-click:

| Script | What it does |
| --- | --- |
| `chrome_list_profiles.py` | List every existing Chrome profile with its name |
| `chrome_open_all_profiles.py` | **Open every profile in its own window at once** |
| `chrome_open_profile.py` | Open one profile by name (fuzzy match) |
| `chrome_profile_work.py` | Work profile + Gmail, Calendar, Drive tabs |
| `chrome_profile_dev.py` | Dev profile + GitHub, Stack Overflow, docs tabs |
| `chrome_profile_banking.py` | Banking profile - keep finance sites isolated |
| ... plus personal / shopping / social / learning / gaming variants | |
| `chrome_incognito.py`, `chrome_new_window.py`, `chrome_open_urls.py` | Window and tab helpers |
| `chrome_history_top.py`, `chrome_bookmarks_dump.py`, `chrome_profile_backup.py` | Data helpers |
| `edge_*` and `firefox_*` | Same ideas for Edge and Firefox |

Works on Windows, macOS and Linux - the scripts find the browser automatically.

## Categories

| Folder | Scripts | What you get |
| --- | --- | --- |
| `chrome-browser/` | 26 | Profile launchers, tabs, history, bookmarks, cache |
| `windows-system/` | 45 | App launchers, admin tools, power actions, cleanup, Wi-Fi |
| `files-folders/` | 26 | Organize, rename, dedupe, zip, backup, sync, tree |
| `images/` | 25 | Resize, compress, convert, watermark, GIFs, screenshots |
| `pdf-office/` | 24 | PDF merge/split/protect, Excel/CSV tools, Word/PPT text |
| `dev-tools/` | 28 | Git helpers, venv, JSON/YAML, API tests, repo hygiene |
| `network-web/` | 17 | IP tools, port scans, downloads, uptime checks |
| `security-privacy/` | 14 | Passwords, checksums, OTP, secret scanning, shredding |
| `productivity/` | 18 | Pomodoro, reminders, notes, journals, morning brief |
| `system-monitor/` | 18 | CPU/RAM/disk, big folders, process and port tools |
| `text-clipboard/` | 13 | Clipboard tools, line ops, extractors, diffs |
| `scraping-data/` | 8 | Tables to CSV, headlines, prices, weather, crypto |
| `fun-extras/` | 8 | Wallpaper shuffle, QR codes, dice, typing test |

## Platform notes

- **Windows-first**: system scripts use Windows tools (netsh, powercfg, winreg,
  os.startfile). Non-Windows users get a clear message instead of a crash.
- Browser, file, image, PDF, text and network scripts are cross-platform.
- Destructive scripts (delete, shutdown, registry) always ask first - type `YES`.

## Safety

- Nothing deletes without an explicit `YES` confirmation.
- Cleanup scripts only touch well-known temp/cache locations.
- `safe_delete.py` moves files to a local `.trash` folder instead of erasing.
- Review any script before running it - they are all short and readable on purpose.

## Roadmap to 1000+

- [x] Wave 1 - 270+ scripts across 13 categories
- [ ] Wave 2 - deep Windows automation (scheduled tasks, printers, network drives)
- [ ] Wave 3 - social & communication helpers, email, bulk messaging prep
- [ ] Wave 4 - AI/OCR helpers, audio-video tools, cloud sync helpers
- [ ] Wave 5 - niche developer tooling, database helpers, CI helpers

## Contributing

PRs welcome. Rules: one script = one job, self-contained, stdlib-first,
confirm before destructive actions, and include the one-line docstring header.

## License

[MIT](LICENSE) - free to use, fork and automate everything.

## Disclaimer

These scripts automate real system actions. Run them on purpose, review what
they do, and never run random scripts (including these) as Administrator
without reading them first.
