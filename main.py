"""One-line out-of-office auto-reply entry for make.fun.

The joke is the gap between the promise and the delivery: a "detailed
handover" sounds responsible and thorough, until the detail turns out to
be two words, emphasised. Bold formatting doing the work of actual
information is a painfully familiar office experience, so the line should
land on first read without needing any setup beyond the away-message
frame itself.
"""

import os

LINE = "Out of office until Tuesday: I left a detailed handover, mostly 'good luck' in bold."


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
