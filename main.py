"""Write the housecat's one-line apology to /output/entry.txt."""

import os

# setup: permintaan maaf + kekacauan yang terjadi
SETUP = "I'm sorry your keyboard is now a coffee pond, "
# pengalihan salah: cangkirnya memang ditaruh di jalur ekor
DEFLECTION = "but you left the cup exactly where my tail was already going, "
# punchline: dibalik jadi pelajaran penataan furnitur
PUNCHLINE = "so really this is a lesson in furniture placement."

ENTRY = SETUP + DEFLECTION + PUNCHLINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
