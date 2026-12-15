"""Entry for One Line, Real Pain: Deploying on a Friday.

Revised draft: reframed the warning as a calendar appointment —
the weekend is booked with the pager and rebranded as confidence —
which is fresher and stays well under the 140-character cap.
Gate: one line, at most 140 characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 140
ENTRY = (
    "Deploying on Friday is just scheduling your weekend with "
    "the pager and calling it confidence."
)


def build_entry() -> str:
    return ENTRY


def check_entry(entry: str) -> None:
    assert "\n" not in entry
    assert 0 < len(entry) <= MAX_CHARS


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
