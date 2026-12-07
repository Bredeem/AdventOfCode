import sys
from collections import defaultdict, deque

from aoc.utils import read_input


def parse(text: str) -> list[str]:
    return text.strip().splitlines()


def distance_from(graph: defaultdict, start: str):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        edge = queue.popleft()
        for nxt in graph[edge]:
            if nxt not in dist:
                dist[nxt] = dist[edge] + 1
                queue.append(nxt)
    return dist


def part1(data: list[str]):
    graph = defaultdict(set)
    for line in data:
        src, dst = line.split("-")
        for d in dst.split(","):
            graph[src].add(d)
            graph[d].add(src)

    corners = []
    for k in graph.keys():
        if len(graph[k]) != 2:
            continue
        corners.append(distance_from(graph, k))

    middle_elem = dict(
        pair for pair in corners[0].items() if all((pair in d.items() for d in corners))
    )
    middle = list(middle_elem.keys())[0]

    return middle


def part2(data: list[str]):

    return None


def main():
    test = "-t" in sys.argv
    data = parse(read_input(__file__, test=test))
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
