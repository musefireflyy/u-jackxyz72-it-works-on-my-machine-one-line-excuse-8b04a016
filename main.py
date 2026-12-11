"""It Works on My Machine: One Line Excuse.

One line, one confession: the excuse that follows "it works on my
machine". The entry text is written to entry.txt inside the output
directory the driver provides ($MAKEFUN_OUTPUT_DIR, falling back to
the literal /output path the server-side grader mounts).
"""

import os

# The excuse itself, in three parts so no single line carries the
# whole sentence: the claim, the hidden .env, and the 3:04 a.m. demo
# disaster. 155 characters total, inside the 200-character gate.
_PARTS = [
    "It works on my machine because the .env with the real API key ",
    "lives only on my laptop \u2014 and production died at 3:04 a.m. ",
    "while the client watched the demo.",
]
LINE = "".join(_PARTS)


def _output_path():
    """Resolve where entry.txt goes for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def main():
    # Sanity guard: the gate is 200 characters, and the line is 155,
    # so this should never trip — it only protects against a future
    # edit accidentally pushing the excuse over the cap.
    assert len(LINE) <= 200, "entry line exceeds the 200-char gate"
    with open(_output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
