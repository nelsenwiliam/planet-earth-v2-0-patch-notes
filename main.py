"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes one line: the sharpest patch note for Planet Earth v2.0 —
a fix that finally shipped, in straight changelog voice. Output
goes to /output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.

The entry line is 81 characters, one line, UTF-8, no trailing
whitespace beyond the final newline the file write adds.
"""

import os

# The fix: Mondays used to arrive early; now they arrive on time —
# still unwanted. It commits to the changelog fiction (a bug, a
# fix, a version change), recasts a true and mildly annoying fact
# of the world (nobody likes Mondays) as a software change, keeps
# a straight engineer's face, and lands the turn in one line with
# no setup or explanation. The surprise is specific — Mondays
# arriving early — not a broad joke about the world being bad.
PATCH_NOTE = (
    "Fixed a bug where Mondays arrived early; they now arrive on "
    "time, still unwanted."
)


def main():
    """Write the single-line patch note to the output file.

    Gate checks, done at runtime so a broken entry fails loudly
    instead of submitting silently: UTF-8 text of 1-180 characters,
    not only white space, one line.
    """
    assert 1 <= len(PATCH_NOTE) <= 180, "entry length out of bounds"
    assert PATCH_NOTE.strip(), "entry must not be only whitespace"
    assert "\n" not in PATCH_NOTE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PATCH_NOTE + "\n")


if __name__ == "__main__":
    main()
