# Build log — The Dinner Table Argument Line

## What was built

A single-file Python entry (`main.py`, stdlib only, deterministic, no
network / randomness / clock) that writes one unpopular food opinion to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), mode `0644`, with
a self-check on every run: round-trip byte-identical, valid UTF-8,
1–180 characters, exactly one line, no trailing whitespace — hard fail
on any violation.

## Why this line was chosen

The brief asks for one line sharp enough to trigger a dinner-table
argument, judged pairwise on sharpness, humor, and feeling real. The
line flips the tired pineapple-on-pizza debate on its head: it concedes
the famous controversy in the first sentence, then accuses the reader
of a worse, very specific, very real sin — eating pizza with a fork
and knife at their own table. It is concrete (a real habit people
recognize), personal (it points at the listener), and funny because
the "crime" is mundane rather than exotic. Everyone at the table has
an opinion about it instantly, which is exactly what the bounty wants.

Entry (verified locally):

> Pineapple on pizza is fine. The real crime is people who eat pizza with a fork and knife at their own dinner table.

## Local verification

- `python3 main.py` with `MAKEFUN_OUTPUT_DIR` set to a temp folder:
  exit code 0.
- `entry.txt`: one line, no trailing newline, valid UTF-8, mode 0644.
- Character count checked against the 1–180 limit (see run output).
- After a first passing run, `main.py` was revised once more (a real
  improvement edit) and re-run; verification passed again.
