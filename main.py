"""Write the housecat's one-line apology to /output/entry.txt."""

import os

ENTRY = (
    "I'm sorry your keyboard is now a coffee pond, but you left the cup "
    "exactly where my tail was already going, so really this is a lesson "
    "in furniture placement."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
