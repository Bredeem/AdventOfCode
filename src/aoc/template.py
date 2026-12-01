import sys

from aoc.utils import read_input


def parse(text: str) -> list[str]:
    """Usual format you want input in. Can be changed for certain tasks"""
    return text.strip().splitlines()


def part1(data: list[str]):

    return None


def part2(data: list[str]):

    return None


def main():
    """Not used by aoc cli but kept so script can be run manually."""
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
