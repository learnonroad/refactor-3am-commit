import os

PARTS = [
    "refactor: taught the billing code to share one brain cell; ",
    "it now fails together, consistently, and with ",
    "much cleaner logs.",
]
ENTRY = "".join(PARTS)


def emit_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    emit_entry()
