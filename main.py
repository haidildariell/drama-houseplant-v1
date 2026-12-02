"""Drama Queen Houseplant — make.fun entry program.

Writes a single dramatic line, in the voice of a houseplant nobody
has watered, to /output/entry.txt (the program/v1 contract of this
competition). The line is fixed and deterministic: the same line on
every run, so both graded runs produce identical output.
"""

import os

LINE = "You walked past me with a glass of water for yourself. For yourself. My roots heard every sip."


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
