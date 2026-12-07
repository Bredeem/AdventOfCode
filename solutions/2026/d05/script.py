import sys
from itertools import product

from aoc.utils import read_input


def parse(text: str) -> list[str]:
    return text.split()


def append(s: str, a: str) -> str:
    if s == "0":
        return a
    return s + a


def multiply(s: str, a: str) -> str:
    return str((int(s) * int(a)))


def divide(s: str, a: str) -> str:
    return str((int(s) // int(a)))


def replace(s: str, a: str, b: str) -> str:
    return s.replace(a, b)


def octal(s: str) -> str:
    return oct(int(s))[2:]


def backspace(s: str) -> str:
    if len(s) == 1:
        return "0"
    return s[:-1]


def do_operation(s: str, button: str):
    if button == "[bksp]":
        return backspace(s)
    elif button == "[oct]":
        return octal(s)
    elif "->" in button:
        a, b = button[1:-1].split("->")
        return replace(s, a, b)
    elif button[1] == "/":
        a = button[2:-1]
        return divide(s, a)
    elif button[1] == "*":
        a = button[2:-1]
        return multiply(s, a)
    else:
        a = button[1:-1]
        return append(s, a)


def part1(data: list[str]):
    reachable = {"0": ()}

    for n in range(1, 4):
        for p in product(data, repeat=n):
            sum = "0"
            for button in p:
                sum = do_operation(sum, button)
            if sum not in reachable.keys():
                reachable[sum] = p

    total = 0
    sorted_keys = sorted(reachable.keys(), key=lambda x: int(x))
    for key in sorted_keys:
        # print(f"{key}:", reachable[key])
        total += int(key)

    return total


def find_combinations(buttons: list[str], unexplored: set[str], numbers: set[str]):
    while len(unexplored) != 0:
        s = unexplored.pop()
        numbers.add(s)
        for b in buttons:
            new_s = do_operation(s, b)
            if len(new_s) > 4:
                continue

            if new_s not in numbers:
                unexplored.add(new_s)


def part2(data: list[str]):
    numbers = set()
    unexplored = set(["0"])
    find_combinations(data, unexplored, numbers)

    total = 0
    for s in numbers:
        total += int(s)
    return total


def main():
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
