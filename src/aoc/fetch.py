import argparse
import shutil
from datetime import date
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]


def default_year() -> int:
    today = date.today()
    return today.year if today.month == 12 else today.year - 1


def fetch(year: int, day: int) -> Path:
    session = (ROOT / "session").read_text().strip()
    url = f"https://adventofcode.com/{year}/day/{day}/input"

    # create dir
    d = ROOT / str(year) / f"d{day:02}"
    d.mkdir(parents=True, exist_ok=True)

    # fetch puzzle input
    input_file = d / "input.txt"
    if not input_file.exists():
        res = requests.get(url, cookies={"session": session}, timeout=10)
        res.raise_for_status()
        input_file.write_text(res.text)
        print(f"Wrote {input_file.relative_to(ROOT)}")

    # make a file for test input
    (d / "test_input.txt").touch()

    # copy over the script template
    script = d / "script.py"
    if not script.exists():
        shutil.copy(ROOT / "template" / "template.py", script)
        print(f"Created {script.relative_to(ROOT)}")

    return d


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch AoC input and create template files"
    )
    parser.add_argument("day", type=int)
    parser.add_argument("--year", "-y", type=int, default=default_year())
    args = parser.parse_args()
    fetch(args.year, args.day)
