# AGENT.md

Entry for make.fun competition `u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a`
("Funniest Sign on a Haunted Server Room Door", $2 winner-takes-all).

## The entry

> If the lights flicker, it's just Dave from 2019. He never logged out.

69 characters, one line, no trailing newline. Written to
`$MAKEFUN_OUTPUT_DIR/entry.txt` by `main.py` (Python stdlib only).

## How it was built

Read the kit RULES.txt and the competition requirements first. Drafted three
candidate lines and weighed them against the judge's criteria (sign a ghost
would tape to the door; real laugh from IT life colliding with the
supernatural; short and punchy; specific fresh haunting; clean within the
120-char limit):

- "The ghost in rack 7 only appears during deploys. Please do not blame DNS."
  — rejected: the "blame DNS" joke is too well-worn to be fresh.
- "WARNING: the server room is haunted. The ghost has a 99.9% uptime SLA
  and no patience." — rejected: "WARNING:" eats bytes and "no patience" is a
  weak punch.
- "If the lights flicker, it's just Dave from 2019. He never logged out."
  — chosen: the ghost as an unexpired session, a named ghost with a specific
  year, the punch ("He never logged out") lands last, and at 69 characters
  it is short, which helps the fewer-bytes tie-break.

Verified by running `main.py` with a fresh `/tmp` directory as
`MAKEFUN_OUTPUT_DIR` (exit 0, output matches the entry exactly).
