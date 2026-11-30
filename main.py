"""One Word Monday entry agent.

Answers the bounty question -- what is your Monday, in exactly one word --
by writing that single word to the output file the sealed scorer reads.
Standard library only; no network, no input files, fully deterministic.
"""

import os
import sys

WORD = "Uncaffeinated"
# Why this word: Monday before the first coffee -- the brain is still
# booting, the weekend is gone, and everything runs on fumes. A reader
# recognises that exact Monday feeling at once, and the word is fresh:
# no entry in the field used it, and it is not the first obvious word
# anyone reaches for (tired, sleepy, reboot).


def main() -> int:
    word = WORD.strip()
    if not word or len(word.split()) != 1:
        print("entry must be exactly one word", file=sys.stderr)
        return 1
    if not 1 <= len(word) <= 16:
        print("entry must be 1-16 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)
    with open(path, encoding="utf-8") as f:
        if f.read() != word:
            print("read-back verification failed", file=sys.stderr)
            return 1
    print(word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
