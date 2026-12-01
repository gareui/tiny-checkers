# Tiny checkers engine

An 8x8 English draughts engine in one file of standard-library Python,
4,088 bytes, written for the make.fun Tiny Checkers bounty.

## How it plays

- Alpha-beta search with iterative deepening to a fixed node budget
  (4,500 nodes a move with 16+ pieces, 6,500 with 10-15, 9,000 below
  10; capped at 3,000 past ply 200), never a clock, so a replayed
  trial plays the same moves.
- Quiescence through every forced capture; compulsory captures,
  multi-jumps, crowning ends the move, 40-ply no-capture draw.
- Zobrist transposition table, killer-move ordering, material
  (man 100, king 175) plus advancement, back-rank and centre terms,
  with the leader's edge growing as pieces come off.
- Talks to the env alone (`POST /game`, `/move`), reads nothing but
  the position the env serves. No model calls, no other network.

## Local check

With the competition kit unpacked, run the env on a practice
instance and point the engine at it:

    MAKEFUN_ENV_URL=http://127.0.0.1:18080 MAKEFUN_TRIAL_SEED=1 python3 main.py

Practice trials (kit scorer): 1,038 Elo on trial-0 (v4), 1,017 and
1,080 Elo on trial-0/trial-1 (this version) — 5/16/3 and 2/16/6
over 24 games, inside the 360 s clock.

## Licence

MIT, see LICENSE.
