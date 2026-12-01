from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read_input(script_file: str, test: bool = False) -> str:
    """Call as read_input(__file__)."""
    name = "test_input.txt" if test else "input.txt"
    return (Path(script_file).parent / name).read_text()


def default_year() -> int:
    today = date.today()
    return today.year if today.month == 12 else today.year - 1
