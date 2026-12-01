import math
import sys
from collections import Counter

from aoc.utils import read_input


def parse(text: str) -> list[str]:
    return text.strip().splitlines()


def part1(data: list[str]):
    cnt = Counter(data)
    most_common = [int(id) for id, _ in cnt.most_common(3)]
    # print(most_common)
    total = math.prod(most_common)

    return total


def part2(data: list[str]):
    cnt = Counter(data)
    least_common = [int(id) for id, _ in cnt.most_common()[-3:]]
    # print(least_common)
    total = math.prod(least_common)

    return total


def main():
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
