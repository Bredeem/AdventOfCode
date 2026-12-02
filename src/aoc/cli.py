import argparse

from aoc.fetch import fetch
from aoc.runner import run
from aoc.utils import default_year


def main() -> None:
    p = argparse.ArgumentParser(prog="aoc")
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("fetch", help="fetch input and create the day folder")
    f.add_argument("day", type=int)
    f.add_argument("-y", "--year", type=int, default=default_year())

    r = sub.add_parser("run", help="run a day's solution (default)")
    r.add_argument("day", type=int)
    r.add_argument("-y", "--year", type=int, default=default_year())
    r.add_argument("-t", "--test", action="store_true", help="use test_input.txt")

    args = p.parse_args()
    if args.cmd == "fetch":
        fetch(args.year, args.day)
    elif args.cmd == "run":
        run(args.year, args.day, test=args.test)
