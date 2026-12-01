# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/m1651/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/m1651/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun: a single-file 8x8 English draughts engine in `main.py` (2,974 bytes, Python 3.13 stdlib only).

## The engine

Alpha-beta search with iterative deepening on a fixed 30,000-node budget per move, capture quiescence, a transposition table for move ordering, captures-first ordering, and an evaluation of material (man 100, king 178) plus man advance/centre and king centralisation terms. Deterministic: no clock, no randomness, so live and replay runs agree.

## How it plays

`main.py` talks to the trial environment at `MAKEFUN_ENV_URL`: it asks for the game in play, sends its moves as the squares its piece stands on in turn (for example `c3d4`, multi-jump `a3c5e7`), and exits when the trial is over. It may read the brief at `MAKEFUN_PROMPT_FILE`.

## Tests

Move generation was cross-checked against an independent brute-force 8x8 reference on 3,000 random positions with zero mismatches; the engine beat a random mover 10-0 and a 1-ply greedy player 6-0 in self-play through a mock environment, and went 3-1-0 against a depth 6-7 searcher of the same family.
