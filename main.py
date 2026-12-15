"""Write the 5 A.M. alarm-clock text entry.

The joke: the pillow, the owner's last ally in bed, has quit one minute
before the alarm. That leaves the clock itself as the new management --
a tiny workplace coup delivered as a wake-up text. No snooze-button
material, no explanation after the punch.
"""

import os

LINE = "Your pillow resigned at 4:59, so congratulations, I'm management now."


def main() -> None:
    assert LINE.endswith(".") and 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
