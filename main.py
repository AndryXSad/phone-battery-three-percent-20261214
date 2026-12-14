"""One line from a phone battery at 3%, written to the grader's output file.

The joke is a single recognisable moment: the flashlight switched on in a
pocket, heroically lighting the owner's keys for hours while the battery
quietly dies. Deadpan report, no stacked complaints, no explained punchline.
"""

import os

# Final line (15 words): first-person battery voice, one specific moment,
# "heroically" carries the deadpan judgment, "since lunch" lands the waste.
LINE = (
    "I'm at 3%—your pocket flashlight has been heroically "
    "illuminating your keys since lunch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
