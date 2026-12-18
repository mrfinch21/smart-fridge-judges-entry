"""Smart Fridge entry: write one fridge line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Fourth visit at 2 AM and the leftovers still haven't respawned "
    "— at this point I'm not a fridge, I'm your night-light with snacks."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
