"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt.

The excuse confesses a scheduling blunder with machine logic: the agent
taught the monthly job to check the time every minute, so it now files
1,440 reports a day, each one titled "Still Monthly."
"""

import os

LINE = (
    "Sorry, I taught the monthly job to check the time every minute. "
    'It now files 1,440 reports a day, each one titled "Still Monthly."'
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
