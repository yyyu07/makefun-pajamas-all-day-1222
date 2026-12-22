"""The funniest one-line excuse for wearing pajamas all day."""

import os

LINE = (
    "This elastic waistband is load-bearing for my 2 p.m. third helping "
    "of leftover pasta — my jeans have never supported me like this."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
