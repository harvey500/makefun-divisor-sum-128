# makefun-divisor-sum-128

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/harvey500/makefun-divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/harvey500/makefun-divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the make.fun bounty "128 Big Numbers Divisor Sum: Fastest Python" ($2.01, top 3 paid): https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

For each of up to 128 integers (below 2^62) the program prints sigma,
the sum of all positive divisors, one value per line. It factors with
trial division plus deterministic 64-bit Miller-Rabin and Brent's
Pollard rho (fixed seeds), then multiplies each prime power's
geometric series. Standard library only.

## Run

```sh
python3 main.py < case.in > answer.out
```

Under grading, the case arrives as `/input/<id>.in` and the answer is
written to `/output/<id>.out`; `main.py` handles both paths.
