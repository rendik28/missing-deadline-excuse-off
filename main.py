from pathlib import Path


EXCUSE_SETUP = "I’m sorry I missed the deadline; my hallucinated config file passed review, "
EXCUSE_PUNCH = "deployed itself, and is now requesting vacation days."
EXCUSE = EXCUSE_SETUP + EXCUSE_PUNCH


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
