# Implementation notes

- Contract: `main.py` reads the single `/input/<id>.in` case (first
  line N, then N integers below 2^62) and writes sigma(X), the sum of
  all positive divisors, one line per integer, to `/output/<id>.out`.
- Method: factor by trial division to 1000, deterministic Miller-Rabin
  witnesses valid below 2^64, and Brent Pollard rho with batched gcd
  and fixed seeds; sigma is the product of prime-power series.
- Ranking is by hidden tests passed (0.75s cap each), ties by smaller
  compressed repo, so the entry stays a single compact file.
