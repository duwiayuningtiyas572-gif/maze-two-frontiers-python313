# maze-two-frontiers-python313

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/duwiayuningtiyas572-gif/maze-two-frontiers-python313/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/duwiayuningtiyas572-gif/maze-two-frontiers-python313/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fastest-path maze solver in pure Python 3.13 that reads every maze in `/input/<id>.in` and writes one shortest-path length (or `-1`) per maze to `/output/<id>.out`. Two engines share one padded byte grid whose row-end newlines double as walls, so neighbour indices never leave the grid, never wrap a row, and need no bounds checks:

- **Bucket A\*** for sparse grids (at most 32% walls): a Manhattan heuristic where a step toward the exit keeps `f = g+h` and a step away raises it by 2, so the priority queue is just two lists. It explores a narrow band around a shortest route instead of the whole reachable area. A pop budget and an `f`-growth abort hand corridor mazes, where the heuristic misleads, back to the other engine after bounded wasted work.
- **Smaller-frontier bidirectional BFS** for dense and corridor mazes: always expanding the smaller frontier keeps work tiny in one-cell corridors and exhausts a trapped side quickly on no-path mazes. First contact is provably optimal: before contact the answer is at least `da+db+1`, and contact exhibits a path of exactly that length. A whole-grid bitboard was measured and rejected: it pays grid-size cost for every step of a many-thousand-move corridor.

Wall-free grids answer by Manhattan distance directly, and one-row/one-column mazes by a single wall scan.

Measured locally (Python 3.12, CPU time, best of repeated runs; the grader runs Python 3.13): the public practice test (6 mazes, 275k cells) solves in about 29 ms; synthetic 320k-cell mazes take about 4 ms open with 1.5% walls, 32 ms at 12% random walls, 84 ms for a looped perfect maze, and 69 ms for a 601x601 perfect maze whose shortest path is 45,904 moves. All public examples match their reference outputs, and thousands of random small and medium mazes match a naive BFS oracle.

## Run it

```sh
python3 main.py < mazes.in
```

With no `/input` directory the program reads mazes from standard input and writes answers to standard output; under the grader it reads the single `/input/<id>.in` file and writes `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=duwi-ayuningtiyas&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
