import shutil
from pathlib import Path

import requests

from aoc.utils import ROOT

TEMPLATE = Path(__file__).parent / "template.py"


def fetch(year: int, day: int) -> Path:
    session = (ROOT / ".aoc_session").read_text().strip()
    url = f"https://adventofcode.com/{year}/day/{day}/input"

    # create dir
    d = ROOT / "solutions" / str(year) / f"d{day:02}"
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
        shutil.copy(TEMPLATE, script)
        print(f"Created {script.relative_to(ROOT)}")

    return d
