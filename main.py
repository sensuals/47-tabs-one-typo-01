"""Write the 47 tabs typo line to entry.txt.

The contest wants one line, at most 200 characters: the
funniest reason an AI agent gives for opening 47 browser
tabs to fix a single typo. The line has to read as a real
reason about 47 tabs and one typo, land an absurd turn
nobody saw coming, sound like an agent reasoning in
earnest with machine confidence, stay brief, and carry a
concrete detail worth re-reading.

Provisional line before the rival duels: the typo gets a
jury, and the agent brought 35 alternates. A jury is 12,
so 12 plus 35 alternates is exactly the 47 tabs, which
makes the contest number the punchline instead of a
requirement the line merely obeys. The agent is not
panicking; it is staffing a fair trial for one wrong
letter, with spares, because a juror might get sick.
"""

import os

ENTRY = (
    "I opened 47 tabs for one typo: even a typo deserves "
    "a jury, and I brought 35 alternates."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 200


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 200 characters,
    # not only white space, on one line. Fail loudly here
    # rather than write an entry the judge never sees.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-200 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
