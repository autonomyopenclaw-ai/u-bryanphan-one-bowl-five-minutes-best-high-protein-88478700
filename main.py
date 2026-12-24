#!/usr/bin/env python3
"""Entry for make.fun's "One Bowl, Five Minutes: Best High-Protein Snack".

Writes one plain-text recipe line to /output/entry.txt (or
MAKEFUN_OUTPUT_DIR when set), 1-180 UTF-8 characters.
"""

import os
import sys


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # v2: sharpened flavor and craving; still no-cook, everyday items only.
    entry = (
        "Swirl peanut butter and honey into thick Greek yogurt, crown "
        "it with crushed peanuts and dark chocolate chips: a no-cook "
        "40g-protein peanut-butter-cup bowl you'll crave nightly."
    )

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)

    print(f"Wrote {len(entry)} chars to {out_path}")


if __name__ == "__main__":
    main()
