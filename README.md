dayplanner-cli

a structured and efficient command-line dayplanner built in python.
[■] minimal · [▲] predictable · [⚙] task-focused

[>] overview

this tool provides a clean cli workflow for adding, editing, listing, and removing scheduled notes. all data is stored in a simple json file (data.json), making it portable and easy to manage.

[#] features

[■] add timestamped notes with unique IDs

[■] edit existing entries with full field replacement

[■] remove tasks safely

[■] bulk-list all stored notes

[∴] auto-notify when a note is scheduled for the next few seconds

[*] json-based storage for transparency and simplicity

[>] installation
git clone <repo-url>
cd dayplanner-cli

[>] usage
add a note
python3 app.py add \
    --id 1 \
    --year 2025 \
    --day 120 \
    --hour 14 \
    --minute 30 \
    --second 0 \
    --note "project meeting"

list all notes
python3 app.py list

remove a note
python3 app.py remove --id 1

edit a note
python3 app.py edit \
    --id 1 \
    --newyr 2025 \
    --newdy 121 \
    --newhr 16 \
    --newmn 45 \
    --newsn 0 \
    --newnt "updated meeting time"

[>] data structure

all records are stored inside data.json in this format:

{
    "id": 1,
    "year": 2025,
    "day": 120,
    "hour": 14,
    "minute": 30,
    "second": 0,
    "note": "project meeting"
}

[∞] design principles

clear structure, minimal surface area, predictable behavior. designed to be read, understood, and extended with ease.

[©] license

fully open — modify, distribute, adapt. credit optional, appreciated.
