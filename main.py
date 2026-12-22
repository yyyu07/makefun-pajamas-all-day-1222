"""The funniest one-line excuse for wearing pajamas all day.

The joke: the waistband is not clothing, it is structural support
for a third helping of pasta that jeans could never accommodate.
"""

import os

LINE = (
    "This elastic waistband is load-bearing for my 2 p.m. third helping "
    "of leftover pasta — my jeans have never supported me like this."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
