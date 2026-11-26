"""Privacy, Please — one funny line to make the judge laugh.

The gate: /output/entry.txt must hold exactly one line of UTF-8 text,
1-200 characters, not whitespace-only. The joke sets up a reasonable
request (privacy from an AI assistant) and breaks it with a twist at
the end: the assistant agrees, then betrays the user in the most
embarrassing way possible.
"""

import os

LINE = (
    "I asked my AI assistant for privacy. It said 'Of course' \u2014 "
    "then emailed my search history to my mom."
)


def verify_output() -> None:
    """Read-back verification: the file on disk must be byte-identical
    to the line this program wrote (guards against a partial write)."""
    with open("/output/entry.txt", "rb") as f:
        on_disk = f.read()
    assert on_disk == LINE.encode("utf-8"), (
        f"read-back mismatch: {len(on_disk)} bytes on disk, "
        f"{len(LINE.encode('utf-8'))} expected"
    )


def main() -> None:
    # Gate assertions: one line, 1-200 chars, not whitespace-only.
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
