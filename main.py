"""Rejected Olympic Sports entry.

Writes exactly one funny line (<= 200 chars) about a sport the Olympics
turned down to /output/entry.txt. Deterministic: same bytes on every run.
No network, no secrets, no dependencies.

The joke: "Men's Synchronised Queueing" reads exactly like a real Olympic
event listing (cf. synchronised diving), the six-hour straight line is the
sport, and the twist lands last -- gold for complaining least, judged on
the very thing queuing makes you do.
"""

import os

ENTRY = (
    "Men's Synchronised Queueing: four Britons stand in a perfectly "
    "straight line for six hours; gold goes to whoever complains the "
    "least about standing in it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
