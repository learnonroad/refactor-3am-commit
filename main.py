"""The 3 A.M. refactor commit message, in one line.

Writes the commit message to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

# The commit message in conventional form: the change, then the payoff.
CHANGE = "refactor: taught the billing code to share one brain cell"
PAYOFF = "it now fails together, consistently, and with much cleaner logs"

ENTRY = f"{CHANGE}; {PAYOFF}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
