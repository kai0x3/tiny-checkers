# Tiny Checkers

A 4 KB checkers engine (English draughts) for the make.fun bounty: bitboard alpha-beta with iterative deepening on a fixed node budget, transposition table, killer and history move ordering, quiescence through forced captures, and a material + piece-square + mobility evaluation.

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kai0x3/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kai0x3/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The engine is `main.py` alone (Python 3.13 standard library): it talks to the
make.fun env, searches to a fixed node budget per move (deterministic, no
clock, no randomness), and plays up to 24 games a trial against the house
ladder.
