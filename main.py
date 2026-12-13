"""Write one product review of being human to entry.txt.

Deterministic: the same review, byte for byte, on every run.
No randomness, no network, no clock, no input files.
"""

import os

REVIEW = (
    "Came with no manual, battery dies nightly, knees expired after "
    "warranty, and my brain buffers mid-conversation \u2014 \u2605\u2605\u2606\u2606\u2606."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
