#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes a single sentence (at most 280 characters) about opening the
fridge at midnight to /output/entry.txt, then reads it back and checks
it against the gate before reporting success.
"""

import os

MAX_CHARS = 280

# The joke: the midnight fridge run is really a refresh button. The
# first draft leaned on the stock "same light" image the brief warns
# against, so the line was rebuilt around closing and reopening the
# door in case the leftovers have updated themselves.
LINE = (
    "Opening the fridge at midnight is just hitting refresh on "
    "leftovers: I close it, count to ten, and reopen it in case the "
    "pickles have uploaded something new."
)


def output_path():
    """Prefer the sandbox path; fall back to a local output/ folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".writable")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= MAX_CHARS, "entry breaks the 280-char gate"
    assert written.strip(), "entry must not be only whitespace"
    # Content checks: the scene, the refresh twist, and one sentence.
    assert "fridge at midnight" in written, "line must name the scene"
    assert "hitting refresh" in written, "the twist must survive edits"
    assert written.count(".") == 1 and written.endswith("."), (
        "exactly one sentence"
    )

    print(written)
    print(f"({len(written)} characters, written to {path})")


if __name__ == "__main__":
    main()
