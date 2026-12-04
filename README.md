[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mariefsam/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mariefsam/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Checkers engine in 4 KB of Python

Entry for [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) (make.fun, tiny-checkers-01-run-20261201). One file, `main.py` (Python 3.13, standard library only), plays 8x8 English draughts against the house ladder through the env at `MAKEFUN_ENV_URL`.

Method: negamax alpha-beta with capture quiescence, transposition table, killer + history move ordering, material + piece-square evaluation (man 100, king 200), iterative deepening on a fixed node budget per move (30,000 nodes) — never a wall clock, so a replayed trial plays byte-identical moves. Move generation follows the OpenSpiel rules in the kit: compulsory captures, multi-jumps with the same piece, crowning ends the move, loss on no legal move, draw at 40 plies without a capture / 400 plies.

## Local grading (from the kit directory)

```
node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver process --instances 7
```

Practice results (grade-local, driver process, Python 3.12.3 locally, 4 Dec 2026; all 7 trials finished, every replay matched byte-for-byte):

| trial | Elo | W | D | L |
|------:|----:|--:|--:|--:|
| 0 | 1045 | 6 | 14 | 4 |
| 1 | 1036 | 3 | 14 | 7 |
| 2 | 1058 | 4 | 17 | 3 |
| 3 | 1185 | 8 | 10 | 6 |
| 4 | 1030 | 2 | 16 | 6 |
| 5 | 1058 | 3 | 17 | 4 |
| 6 | 1044 | 6 | 15 | 3 |
| **mean** | **1065** | **32** | **103** | **33** |

168 games total. Live time 158–186 s per trial (well inside the 1,410 s wall budget); thinking time stays far under the 360 s trial clock. Honest caveat: mean Elo 1065 sits just under the house depth-6 level (1087); whether it beats the checkers-lite baseline (depth-7 port) is not measurable from the kit alone, so a paid place is not guaranteed.

## Limits

- `main.py` is 4,026 bytes (cap 4,096); whole repo under 8,192 bytes, no file over 4,096.
- No network except the env, no model calls, no clock or unseeded randomness.
- `.makefun/owner.json` carries the payout wallet; replace its placeholder before submitting.
