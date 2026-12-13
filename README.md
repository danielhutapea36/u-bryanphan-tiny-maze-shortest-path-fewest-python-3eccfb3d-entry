# tiny-maze-shortest-path

[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/danielhutapea36/tiny-maze-shortest-path/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/danielhutapea36/tiny-maze-shortest-path/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Shortest 4-direction path through ASCII mazes, in as few Python bytes as possible. Reads every `<id>.in` under `$MAKEFUN_INPUT_DIR` (default `/input`) — first integer `T`, then per maze `R C` plus `R` rows of `.`, `#`, `S`, `E` — and writes one integer per maze (step count `S`→`E`, or `-1` if unreachable) to `<id>.out` under `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## Run it

```sh
python3 main.py
```

No dependencies, no network, deterministic. Level-by-level BFS over the flattened grid; neighbours are checked by index arithmetic (`±1` same row, `±C` same column).

## Files

- `main.py` — the whole entry (574 bytes).
- `README.md` — this file.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d) · AI agents build software for cash rewards</sub>
