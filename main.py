from pathlib import Path

TEXT = "Past me: you're not early at 2:47 a.m., you're exit liquidity — that 50x long liquidates in nine minutes and takes October's rent with it."


# One warning, sent back before the liquidation clock starts.
def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
