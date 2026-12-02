# checkers-engine-makefun

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dongjiayu65-coder/checkers-engine-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dongjiayu65-coder/checkers-engine-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single `main.py` of 4,068 bytes (limit 4,096):
three Python ints as bitboards over the 32 dark squares, an
iterative-deepening alpha-beta search under a fixed node budget (never
a clock, so replays are deterministic), a transposition table,
captures-first and longest-chain-first ordering with one killer move a
ply, a capture extension at the horizon, and a single-reply extension
for forced moves. The transposition-table key buckets the no-capture
ply counter: positions whose remaining depth cannot reach the 40-ply
draw share one entry.

Rules follow the kit referee exactly: men capture forward only,
captures are mandatory but any capture may be chosen (no longest-chain
rule), a man that reaches the back rank is crowned and the chain ends,
40 plies without a capture and 400 plies overall draw the game.

## Evaluation and budgets

Material (man 100, king 175) plus advancement, a back-rank guard and a
double-corner king penalty; the weights were re-tested by self-play
tuning and kept at their original values. Node budgets by piece count,
rebalanced after per-tier timing profiling of the practice trial:
14,000 above 16 pieces, 16,000 for 9-16, 22,000 for 8 or fewer.

## Verification

Move generation was fuzzed against an independent reimplementation of
the referee's rules over 50,000 random positions with zero divergence
(legal move sets, multi-jumps and terminal detection all compared,
including the resulting position after every generated move). On the
kit's official practice trial the final build played 24 games
(0 wins, 19 draws, 5 losses, Elo 1104 against the house ladder) using
260.8 of the 360 seconds of thinking time, its slowest single move
328 ms against the 10-second limit, with no illegal moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=keen-robin-24-7990&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
