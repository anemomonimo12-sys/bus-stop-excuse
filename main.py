"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "I saw you waving, but my timetable had me at your stop at 7:42, "
    "it was only 7:41, and I wasn't about to let one eager human "
    "make an honest bus look early."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
