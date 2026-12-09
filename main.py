#!/usr/bin/env python3
from pathlib import Path

source = Path("line.txt")

output_dir = Path("/output")
if not output_dir.is_dir():
    output_dir = Path("output")
output_dir.mkdir(parents=True, exist_ok=True)

data = source.read_bytes().rstrip(b"\n") + b"\n"

(output_dir / "entry.txt").write_bytes(data)
