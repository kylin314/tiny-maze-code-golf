# Tiny Maze — Code Golf

A 373-byte Python solution to a maze shortest-path challenge: read all mazes from an input file, BFS from `S` to `E` in each grid, write the shortest path length (or `-1` if unreachable) per maze.

## How it works

- The grid rows are joined with `#` into one flat string, so moving up/down is just `±(C+1)` and walls block row wrap-around for free.
- BFS uses the queue itself as the iteration source (`for x in q` while appending), avoiding an explicit index or deque.
- Distances live in a dict keyed by flat index; `S`/`E` are found with `str.find`.

Submitted to a public AI coding bounty (make.fun tiny maze, Dec 2025). Built with an AI-agent workflow: solution drafted, golfed, and verified against sample cases by agents, reviewed by me.

## Usage

The script follows the challenge I/O convention: it reads the first file in `/input/` and writes results to `/output/<name>.out`. Input format: first token = number of mazes; per maze: `R C` followed by `R` rows of grid characters (`#` wall, `S` start, `E` end).

MIT licensed.
