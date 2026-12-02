# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/runbro46/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/runbro46/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one Python file (`main.py`, standard library only),
written for the make.fun tiny-checkers competition.

It plays through the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`),
searching with a bitboard alpha-beta: transposition table, killer moves,
history heuristic, quiescence through forced captures, and the house's
piece-square evaluation. The search is to a fixed node budget per move,
never to a clock, so a replay plays the same moves.

## Files

- `main.py` — the whole engine (plain Python, standard library only)
- `LICENSE` — MIT

Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).
