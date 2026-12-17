from pathlib import Path


LINE = "Every night he punches me into shape and calls it fluffing; this morning I finally filed for workplace revenge - forty extra minutes, served warm."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
