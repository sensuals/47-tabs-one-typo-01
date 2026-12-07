"""Write the 47 tabs typo line to entry.txt.

The contest wants one line, at most 200 characters: the
funniest reason an AI agent gives for opening 47 browser
tabs to fix a single typo. The line has to read as a real
reason about 47 tabs and one typo, land an absurd turn
nobody saw coming, sound like an agent reasoning in
earnest with machine confidence, stay brief, and carry a
concrete detail worth re-reading.

Version 2, locked by the round 1 decider judge after
the kelp line placed 152 of 1,734 at 62.01 percent.
The spellcheck checks one word per call, so the agent
opened 47 tabs for the typo in your 47-word recovery
phrase, got 46 right, and tab 47 is asking for the
money. The number 47 does triple duty (tabs, words,
the tab that turns), the scene is second person with
a real stake (a recovery phrase guards money), the
agent reasons in earnest about a one-word-per-call
limit, and the last tab asking for the money is the
absurd turn a judge can picture. The decider scored
it 20 wins to 8 against the round 1 bar, sweeping
all five neighbours and the kelp line itself.
"""

import os

ENTRY = (
    "My spellcheck checks one word per call, so I opened "
    "47 tabs for the typo in your 47-word recovery phrase. "
    "I got 46 right. Tab 47 is asking for the money."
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
