#!/usr/bin/env python3
"""Entrypoint for make.fun bounty: Why Every Variable Is Now data2.

Writes the single-line entry to /output/entry.txt (UTF-8).
Honors ENTRY_OUTPUT env var for local testing.
Stdlib only, deterministic.
"""
import os

ENTRY = "I renamed every variable to data2 so merge conflicts resolve themselves: both branches now contain identical lines, and git correctly reports there was never anything to merge."


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
