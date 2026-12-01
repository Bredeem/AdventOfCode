# Advent of Code
This repo contains my solutions to [Advent of Code](https://adventofcode.com/) tasks written in Python.


## Running with uv
```sh
uv sync
uv run aoc 1                   # fetch input + create 2026/d01/ (needs ./session cookie)
uv run 2026/d01/script.py -t   # run (-t for test input)
```

## Getting the session cookie
1. Log in to <https://adventofcode.com/>
2. Go to a puzzle and open the input.
3. Open developer options in the browser and view the request in the network tab.
4. Find the session cookie in the cookie tab.
5. Copy it to a file named `session` in the root of this repo.

