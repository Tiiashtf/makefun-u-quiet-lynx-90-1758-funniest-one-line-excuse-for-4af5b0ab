"""Write one funny excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 a pigeon stared me down like it knew my secrets, "
    "and I refused to be the first one to blink."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
