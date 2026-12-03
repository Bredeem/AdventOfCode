import sys

from aoc.utils import read_input


def parse(text: str):
    return [[c for c in line] for line in text.strip().splitlines()]


def find_normal_squares(row_idx: int, col_idx: int, grid: list[list[str]]):
    squares = 0
    top_left_idx = col_idx
    # Find trees to the right of input pos
    for j in range(col_idx + 1, len(grid[row_idx])):
        if grid[row_idx][j] == "#":
            top_right_idx = j

            bottom_row = row_idx + (top_right_idx - top_left_idx)

            if bottom_row < len(grid):
                if (
                    grid[bottom_row][top_left_idx] == "#"
                    and grid[bottom_row][top_right_idx] == "#"
                ):
                    squares += 1

    return squares


def part1(data: list[list[str]]):
    squares = 0

    for i, row in enumerate(data):
        for j, point in enumerate(row):
            if point == "#":
                squares += find_normal_squares(i, j, data)

    return squares


def in_bounds(pos: tuple[int, int], grid: list[list[str]]) -> bool:
    if 0 <= pos[0] and pos[0] < len(grid) and 0 <= pos[1] and pos[1] < len(grid[0]):
        return True
    return False


def find_roatated_squares(row_idx: int, col_idx: int, grid: list[list[str]]):
    squares = 0
    # Find trees to the right and below of input pos
    for i in range(row_idx, len(grid)):
        for j in range(col_idx + 1, len(grid[row_idx])):
            if grid[i][j] == "#":
                distance = (i - row_idx, j - col_idx)
                rot = [
                    (row_idx + distance[1], col_idx - distance[0]),
                    (i + distance[1], j - distance[0]),
                ]
                if (
                    in_bounds(rot[0], grid)
                    and in_bounds(rot[1], grid)
                    and grid[rot[0][0]][rot[0][1]] == "#"
                    and grid[rot[1][0]][rot[1][1]] == "#"
                ):
                    squares += 1

    return squares


def part2(data: list[list[str]]):
    squares = 0

    for i, row in enumerate(data):
        for j, point in enumerate(row):
            if point == "#":
                squares += find_roatated_squares(i, j, data)

    return squares


def main():
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
