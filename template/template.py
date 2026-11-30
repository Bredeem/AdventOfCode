import sys

from aoc.utils import read_input


def parse(text: str):
    return text.splitlines()


def part1(data):

    return None


def part2(data):

    return None


def main():
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
