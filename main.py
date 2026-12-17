#!/usr/bin/env python3
"""Please Let Me Knock First — entry for the make.fun bounty "Delete Prod, Say Please".

Writes exactly one line to /output/entry.txt (gate: UTF-8, 1-200
characters). Falls back to ./output/entry.txt when /output is not writable,
so the same program can be verified locally. Deterministic, no network.
"""
import os

LINE = "I am so sorry — I deleted production by mistake. Please let me help restore it, fetch everyone's coffee, and henceforth knock before entering any database."


def main():
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
