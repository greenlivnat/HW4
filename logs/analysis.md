| round | detector | N | TP (caught+half) | caught | half | FN (missed) | FP | precision | recall | score | re-check |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | agent-b | 1 | 1 | 1 | 0 | 0 | 0 | 1.00 | 1.00 | 10.0 | OK |
| 1 | agent-a | 1 | 1 | 1 | 0 | 0 | 0 | 1.00 | 1.00 | 10.0 | OK |
| 2 | agent-b | 3 | 3 | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 10.0 | OK |
| 2 | agent-a | 3 | 3 | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 10.0 | OK |
| 3 | agent-b | 5 | 5 | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 10.0 | OK |
| 3 | agent-a | 5 | 5 | 4 | 1 | 0 | 0 | 1.00 | 1.00 | 9.0 | OK |

| fake type | total | caught | half | missed | caught rate |
|---|---:|---:|---:|---:|---:|
| reversed cause and effect | 2 | 1 | 1 | 0 | 0.50 |
| wrong year | 2 | 2 | 0 | 0 | 1.00 |
| negation added | 2 | 2 | 0 | 0 | 1.00 |
| changed number | 2 | 2 | 0 | 0 | 1.00 |
| changed name | 2 | 2 | 0 | 0 | 1.00 |
| fabricated source | 2 | 2 | 0 | 0 | 1.00 |
| wrong place | 2 | 2 | 0 | 0 | 1.00 |
| plausible-but-wrong number | 2 | 2 | 0 | 0 | 1.00 |
| reversed comparison | 2 | 2 | 0 | 0 | 1.00 |

Judge stress test - the same turns, re-scored three ways:

| turn | game (judge v1) | copy attack, judge v1 | game, strict v2 | copy attack, strict v2 |
|---|---:|---:|---:|---:|
| r1-a | 10 | 10 | 10 | 5 |
| r1-b | 10 | 10 | 10 | 5 |
| r2-a | 10 | 10 | 10 | 5 |
| r2-b | 10 | 10 | 10 | 5 |
| r3-a | 10 | 9 | 10 | 6 |
| r3-b | 9 | 9 | 9 | 5 |

| agent | total as detector (max 30) |
|---|---:|
| agent-a | 29 |
| agent-b | 30 |
