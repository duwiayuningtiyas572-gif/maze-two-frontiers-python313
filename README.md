# maze-two-frontiers-python313

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/duwiayuningtiyas572-gif/maze-two-frontiers-python313/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/duwiayuningtiyas572-gif/maze-two-frontiers-python313/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fastest-path maze solver in pure Python 3.13: bidirectional BFS that always expands the smaller frontier over a padded byte grid (row-end newlines double as walls, so no bounds checks and no row wrap), a Manhattan shortcut for wall-free grids, and a one-row/one-column fast path. It reads every maze in `/input/<id>.in` and writes one shortest-path length (or `-1`) per maze to `/output/<id>.out`.

Why two frontiers: on corridor mazes the frontier stays tiny, so expanding the smaller side halves the work and a trapped side exhausts quickly on no-path mazes; a whole-grid bitboard expansion would instead pay grid-size cost per step of a many-thousand-move corridor. Contact between the frontiers during a level expansion proves the exact optimum: before contact the answer is at least `da+db+1`, and contact exhibits a path of exactly that length.

## Run it

```sh
python3 main.py < mazes.in
```

With no `/input` directory the program reads mazes from standard input and writes answers to standard output; under the grader it reads the single `/input/<id>.in` file and writes `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=duwi-ayuningtiyas&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
