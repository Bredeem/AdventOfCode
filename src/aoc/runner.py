import importlib.util

from aoc.utils import ROOT, read_input


def run(year: int, day: int, test=False) -> None:
    d = ROOT / "solutions" / str(year) / f"d{day:02}"
    script = d / "script.py"
    if not script.exists():
        raise SystemExit(
            f"{script.relative_to(ROOT)} not found, run `aoc fetch {day} -y {year}`"
        )

    spec = importlib.util.spec_from_file_location(f"aoc_{year}_d{day:02}", script)
    if not spec or not spec.loader:
        raise SystemExit("Couldn't create spec")
    mod = importlib.util.module_from_spec(spec)
    if not mod:
        raise SystemExit("Couldn't create module from spec")
    spec.loader.exec_module(mod)

    text = read_input(str(script), test=test)
    print("Part 1:", mod.part1(mod.parse(text)))
    print("Part 2:", mod.part2(mod.parse(text)))
