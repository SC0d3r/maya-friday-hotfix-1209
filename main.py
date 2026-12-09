#!/usr/bin/env python3
from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parent
    data = (base / "line.txt").read_bytes()
    # Keep the line's content exactly, but normalize the ending to one newline.
    output = data.rstrip(b"\n") + b"\n"

    out_dir = Path("/output") if Path("/output").is_dir() else base / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(output)


if __name__ == "__main__":
    main()
