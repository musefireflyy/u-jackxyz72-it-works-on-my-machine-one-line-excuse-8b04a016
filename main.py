"""It Works on My Machine: One Line Excuse.

Writes one line — the excuse after "it works on my machine" — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR when the driver sets it).
"""

import os

# The line: a specific confession. The .env with the real API key lives
# only on the author's laptop, and production died at 3:04 a.m. while
# the client watched the demo. 155 characters, inside the 200 cap.
LINE = (
    "It works on my machine because the .env with the real API key "
    "lives only on my laptop \u2014 and production died at 3:04 a.m. "
    "while the client watched the demo."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
