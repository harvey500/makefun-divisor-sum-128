"""Sigma(X) for up to 128 integers below 2^62.

Factor first (trial division, deterministic 64-bit Miller-Rabin,
Brent Pollard rho with fixed seeds), then multiply the geometric
series of each prime power. Deterministic output across runs.
"""

import os
from math import gcd as _gcd

_flags = bytearray(b"\x01") * 1001
_flags[:2] = b"\x00\x00"
for _v in range(2, 32):
    if _flags[_v]:
        _flags[_v * _v :: _v] = bytes(len(_flags[_v * _v :: _v]))
TRIAL = tuple(i for i in range(1001) if _flags[i])
WITNESSES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_memo = {}


def prime_p(n):
    if n < 2:
        return False
    for p in TRIAL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    odd = n - 1
    twos = (odd & -odd).bit_length() - 1
    odd >>= twos
    for base in WITNESSES:
        a = base % n
        if not a:
            continue
        cur = pow(a, odd, n)
        if cur in (1, n - 1):
            continue
        for _ in range(twos - 1):
            cur = cur * cur % n
            if cur == n - 1:
                break
        else:
            return False
    return True


def split(n):
    attempt = 0
    while True:
        attempt += 1
        y, c, batch = attempt + 1, attempt + 2, 64
        g = span = prod = 1
        anchor = saved = 0
        while g == 1:
            anchor = y
            for _ in range(span):
                y = (y * y + c) % n
            done = 0
            while done < span and g == 1:
                saved = y
                for _ in range(min(batch, span - done)):
                    y = (y * y + c) % n
                    prod = prod * abs(anchor - y) % n
                g = _gcd(prod, n)
                done += batch
            span *= 2
        if g == n:
            g = 1
            while g == 1:
                saved = (saved * saved + c) % n
                g = _gcd(abs(anchor - saved), n)
        if g != n:
            return g


def collect(n, bag):
    if n == 1:
        return
    known = _memo.get(n)
    if known is not None:
        bag.extend(known)
        return
    if prime_p(n):
        bag.append(n)
        return
    d = split(n)
    start = len(bag)
    collect(d, bag)
    collect(n // d, bag)
    _memo[n] = sorted(bag[start:])


def sigma(value):
    # factor completely, then fold equal primes into one series each
    found = []
    rest = value
    for p in TRIAL:
        if p * p > rest:
            break
        while rest % p == 0:
            found.append(p)
            rest //= p
    if rest > 1:
        collect(rest, found)
    found.sort()
    total = 1
    idx = 0
    while idx < len(found):
        prime = found[idx]
        series = 1
        power = 1
        while idx < len(found) and found[idx] == prime:
            power *= prime
            series += power
            idx += 1
        total *= series
    return total


def render(raw):
    values = [int(tok) for tok in raw.split()]
    if not values:
        return ""
    answers = [str(sigma(x)) for x in values[1 : values[0] + 1]]
    return "\n".join(answers) + "\n"


def run():
    cases = []
    if os.path.isdir("/input"):
        cases = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if not cases:
        import sys

        sys.stdout.write(render(sys.stdin.buffer.read()))
        return
    os.makedirs("/output", exist_ok=True)
    for case in cases:
        with open(os.path.join("/input", case), "rb") as src:
            payload = src.read()
        target = os.path.join("/output", case[:-3] + ".out")
        with open(target, "w") as dst:
            dst.write(render(payload))


if __name__ == "__main__":
    run()
