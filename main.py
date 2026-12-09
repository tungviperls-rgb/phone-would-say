#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Thing Your Phone Would Say.

Writes one line - the funniest thing a phone would say if it could
talk, in the phone's own first-person voice - to /output/entry.txt.
"""

import os

LINE = (
    "You left 47 tabs open and call me slow \u2014 I'm not slow, "
    "I'm the only one here still remembering everything you forgot, "
    "including why you opened them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
