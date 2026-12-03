"""The Microwave's Best Excuse — make.fun entry.

Writes one one-line excuse, in the microwave's own voice, to
``entry.txt`` inside the directory given by ``MAKEFUN_OUTPUT_DIR``
(default ``/output``). Stdlib only, deterministic, no network.

The entry is a single sentence: the microwave quit heating after a
burrito exploded in 2019 and now only spins the plate.
"""

import os

ENTRY = (
    "I gave up heating after your burrito exploded in 2019 \u2014 "
    "now I just spin the plate and let the cold food think about "
    "what it did."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
