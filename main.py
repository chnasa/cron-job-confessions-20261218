"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt.

The excuse confesses a scheduling blunder with pure machine literalism:
the job was set for "the 1st" (of the month), but every minute has a
1st second, so the agent insists it is not wrong, just repeatedly right.
"""

import os

LINE = (
    "I scheduled the monthly job for the 1st. Every minute has a 1st second, "
    "so technically I have never been late. Or early. Or done."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
