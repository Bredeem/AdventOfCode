import sys
from collections import OrderedDict
from itertools import product

from aoc.utils import read_input

LETTERS = "roygbv"


def parse(text: str) -> list[str]:
    return text.strip().splitlines()


def string_match(s: str, pattern: str):
    p = pattern * (len(s) // len(pattern) + 1)
    for i in range(len(s)):
        if s[i] != "?" and s[i] != p[i]:
            return False
    return True


# Unefficient, works on short codes
def find_shortest_instruction(code: str):
    unique_letters = list(OrderedDict.fromkeys(code))
    if "?" in unique_letters:
        if len(unique_letters) == 1:
            return 1
        unique_letters.remove("?")
    for n in range(len(unique_letters), len(code) + 1):
        for p in product(unique_letters, repeat=n):
            if string_match(code, "".join(p)):
                return len(p)

    print(code)
    print("Shouldn't be reachable")
    return -9999


def part1(data: list[str]):
    instructions = 0

    for code in data:
        # res = find_shortest_instruction(code)  # Original part1 code
        res = find_instuction_length(code)  # Using part2 code
        # print(res)
        instructions += res

    return instructions


def letter_check(c: str, length: int, start_pos: int, code: str):
    i = start_pos
    while i < len(code):
        if code[i] != "?" and code[i] != c:
            return False
        i += length

    return True


def efficient_find(length: int, code: str):
    for i in range(length):
        possible = False
        for c in LETTERS:
            if letter_check(c, length, i, code):
                possible = True
                break
        if not possible:
            return False
    return True


def find_instuction_length(code: str):
    for n in range(1, len(code) + 1):
        if efficient_find(n, code):
            return n
    print("Shouldn't be reachable")
    return -9999


def part2(data: list[str]):
    code = "".join(data)
    return find_instuction_length(code)


def main():
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
