"""Entry for make.fun competition
u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658:
"The Funniest One-Line Thing Your Laptop Said Before Dying".

Writes one line (English, 1-120 characters): a dying laptop's last
words, addressed to the many tabs it carried - including the one that
has been playing music from somewhere since Tuesday.

Standard library only. No network, no reads outside this repository.
"""

import os

LINE = (
    "At 1%, tell my 47 tabs I loved them - "
    "even the one playing music since Tuesday."
)

MAX_CHARS = 120  # competition gate: one line, 1-120 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip guard (parent revision).
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"


if __name__ == "__main__":
    main()
