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

    # v1 draft: no-cook Greek yogurt bowl, high protein, everyday items.
    entry = (
        "Stir peanut butter and honey into thick Greek yogurt, "
        "top with crushed peanuts and dark chocolate chips: "
        "a 40g-protein peanut butter cup bowl, no cooking."
    )

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)

    print(f"Wrote {len(entry)} chars to {out_path}")


if __name__ == "__main__":
    main()
