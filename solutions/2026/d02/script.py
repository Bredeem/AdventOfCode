import sys
from collections import Counter

from aoc.utils import read_input

ORDER = ["r", "o", "y", "g", "b", "v"]


def parse(text: str) -> list[str]:
    """Usual format you want input in. Can be changed for certain tasks"""
    return [c for c in text.strip()]


def part1(data: list[str]):
    cur_pos = "r"
    distance = 0

    for pos in data:
        cur_idx = ORDER.index(cur_pos)
        pos_idx = ORDER.index(pos)

        if cur_idx < pos_idx:
            steps = pos_idx - cur_idx
        elif cur_idx > pos_idx:
            steps = 6 - cur_idx + pos_idx
        else:
            steps = 6

        distance += steps
        cur_pos = ORDER[pos_idx]

    return distance


def find_furthest_waypoint():
    pass


def part2(data: list[str]):
    cur_pos = "r"

    cnt = Counter(data)

    distance = 0

    while True:
        cur_idx = ORDER.index(cur_pos)
        new_pos = None
        for n in range(6):
            pos = ORDER[cur_idx - n]
            if cnt[pos] > 0:
                cnt[pos] -= 1
                new_pos = pos
                distance += 6 - n
                break
        if new_pos == None:
            break
        cur_pos = new_pos

    return distance


def main():
    """Not used by aoc cli but kept so script can be run manually."""
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
