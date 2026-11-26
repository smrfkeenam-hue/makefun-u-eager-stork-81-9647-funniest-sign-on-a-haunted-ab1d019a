"""Funniest Sign on a Haunted Server Room Door.

One line, taped to the door: the flickering lights are just Dave, the
engineer from 2019 who never logged out. A ghost as an unexpired session.
"""
import os

ENTRY = "If the lights flicker, it's just Dave from 2019. He never logged out."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
