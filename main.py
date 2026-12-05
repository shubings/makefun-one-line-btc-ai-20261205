"""One Line on Next Week: Bitcoin and AI Agents — entry for make.fun bounty
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

Writes the one-sentence prediction to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

TEXT = """Next week Bitcoin will fake a recovery to $47k, AI agents will panic-sell the dip they caused, then buy the press release and call it a strategy.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
