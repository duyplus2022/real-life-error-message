"""Adulting.exe Has Stopped Responding.

Make.fun entry for "Funniest Error Message for Real Life Wins":
writes one single-sentence error message to entry.txt.
"""

import os

ENTRY = "Error 0x8E03: adulting.exe stopped responding; your laundry has entered its third day as a chair-based storage system."

def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
