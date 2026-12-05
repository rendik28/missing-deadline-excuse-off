from pathlib import Path


EXCUSE = "I’m sorry I missed the deadline; my hallucinated config file passed review, deployed itself, and is now requesting vacation days."


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
