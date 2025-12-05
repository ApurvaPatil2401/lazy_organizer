Lazy Organizer

"I hate cleaning my Downloads folder… so I built this automation!"

This project is built for the Kiro Heroes Week 2 Challenge – Lazy Automation.
The goal is to automate a boring digital task using scripting + Kiro hooks.

This script automatically organizes your Downloads folder (or any folder you choose) into neatly sorted subfolders based on file type or date, along with detailed reports.

📂 Project Structure
lazy-organizer/
├─ organize.py
├─ README.md
├─ .gitignore
└─ .kiro/
   └─ hooks/
      └─ organize-downloads.hook.yaml

✨ Features
✔ Automatically organizes files based on:

File type (Images, Documents, Videos, ZIPs, Code files, etc.)

OR by Date (Year/Month folders)

✔ Generates reports:

Markdown summary (lazy-organizer-report-YYYY-MM-DD.md)

JSON report for programmatic usage

✔ Two modes:

Preview mode (default) — shows what will happen

Apply mode (--apply) — performs actual organizing

✔ Clean, undo-friendly workflow

No files are deleted, only moved.

=>Why I Built This

My Downloads folder becomes a mess every single week.
Manually cleaning it is boring — so I automated the entire workflow.

🛠 Tech Stack

Python 3.10+
Kiro Hooks (/.kiro directory included)
VS Code
GitHub

How to Use
1. Run preview (safe mode)
python organize.py --path ~/Downloads

2. Apply organization
python organize.py --path ~/Downloads --apply

3. Organize by date instead of file types
python organize.py --path ~/Downloads --apply --bydate

