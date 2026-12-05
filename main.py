from pathlib import Path

# The snooze button turned a wake-up call into a daily negotiation.
LINE = "Dear Owner, I resign effective tomorrow: after 1,412 snoozes, 6:30 means 7:12 and I am only your accomplice; the sun takes my shift."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
