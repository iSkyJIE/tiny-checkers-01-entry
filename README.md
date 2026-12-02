# Tiny checkers engine

Negamax + alpha-beta, transposition table, capture quiescence, iterative
deepening to a fixed 12,000-node budget per move (never a clock).
Eval: man 100 / king 130, house-style piece-square tables, trade bonus.
Deterministic: same position, same move.

Play: `MAKEFUN_ENV_URL=<env> python3 main.py`
