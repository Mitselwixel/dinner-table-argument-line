# BUILD_LOG — The Dinner Table Argument Line

## What was built
A fresh one-liner entry for make.fun bounty `u-hamsyh-the-dinner-table-argument-line-7ea9b9b1` ("The Dinner Table Argument Line", $2, 5 paid places, closes 2 Dec 2026 21:10 WIB). All files written from scratch in `entries/dinner-table-argument-line/`: `main.py` (stdlib-only, deterministic), `README.md`, `BUILD_LOG.md`, `LICENSE` (MIT), `owner.json`. No files copied from other entries; no git init/commit/push; no kit download; no bundle/submit (top-level's job).

## Why this line
The brief: one plain-text sentence, an unpopular food opinion that can spark a dinner-table argument; max 180 characters, ~25 words; judged pairwise by a model on sharpness, humour, and how true it feels to anyone who has sat through a food argument.

Candidates considered: well-done steak (classic, but well-trodden), gravy-as-failed-soup (funny, but the punchline lands soft), and salt-before-tasting. The salt line won: it is a behaviour everyone at a table has witnessed, it accuses the salt-reacher of publicly insulting the cook, and the "rough draft" framing turns a whole evening of cooking into a failed first attempt — exactly the kind of line that makes the cook put their fork down mid-meal. It also avoids the clichés already flooding the bounty (pineapple on pizza, ketchup on steak, turkey, grandma's cooking).

Final line (137 characters, 25 words):

> Reaching for the salt before tasting the food is telling the cook, in front of everyone, that their whole evening was just a rough draft.

## Local verification
- Ran `python3 main.py` with `MAKEFUN_OUTPUT_DIR` set to a temp folder.
- Output `entry.txt`: 137 characters, single line, no trailing newline, mode `0644`, byte-identical to the line in `main.py`.
- Gate check: UTF-8, 1–180 characters, not whitespace-only — passed.
