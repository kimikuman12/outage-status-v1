"""A 3 A.M. outage status page one-liner."""

import os

LINE = "3:04 a.m.: All systems operational, except the one you're reading this on, which is politely on fire."


def main() -> None:
    print(LINE)
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
