[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Ryanefri10/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Ryanefri10/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine — make.fun tiny-checkers-01-run-20261201

A checkers engine in at most 4,096 bytes of Python (this `main.py` is
4,033 bytes). Competition: "The strongest checkers engine in 4 KB of
Python", $250 pot (1st $60, top 10 paid), entries open 2026-12-01
04:00 UTC, deadline 2026-12-08 04:00 UTC.

## Engine

- 8x8 English draughts, OpenSpiel dialect: compulsory captures,
  multi-jumps, crowning ends the move, no legal move loses, 40 quiet
  plies or 400 plies draws.
- Bitboards, alpha-beta with iterative deepening to a fixed node
  budget (3,000 nodes with 18+ pieces, 6,000 with 12–17, 12,000
  below 12), principal-variation search, quiescence through forced
  captures, transposition table, killer moves and history ordering,
  capture-first.
- Eval: man 100, king 300, piece-square terms (advancement, centre,
  back rank, king centrality) plus a trade term that grows the
  material lead as pieces come off.
- Deterministic: fixed node budgets, no clock, no unseeded random.
  Talks to the env at `MAKEFUN_ENV_URL` only; no model calls.

## Local grade

Run against the kit env (practice trial 0) and scored with the kit
scorer; see the submission record for the result.
