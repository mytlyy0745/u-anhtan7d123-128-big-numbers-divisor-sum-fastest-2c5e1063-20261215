"""Sum of divisors for up to 128 integers below 2^62.

Deterministic Miller-Rabin for <2^64 plus Pollard-Brent factoring.
Reads /input/<id>.in and writes /output/<id>.out (or argv paths / stdin).
"""
import os
import sys
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # exact < 2^64


def is_prime(n):
    for p in SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """A nontrivial factor of composite n (Pollard-Brent, fixed seeds)."""
    if n % 2 == 0:
        return 2
    r = isqrt(n)
    if r * r == n:
        return r
    c = 1
    while True:
        y, span, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(span):
                y = (y * y + c) % n
            k = 0
            while k < span and g == 1:
                ys = y
                for _ in range(min(128, span - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            span *= 2
        if g == n:  # batch caught both factors: replay it step by step
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def sigma(x, cache={}):
    if x in cache:
        return cache[x]
    fac, m = {}, x
    for p in SMALL:
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
    stack = [m] if m > 1 else []
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        if is_prime(n):
            fac[n] = fac.get(n, 0) + 1
        else:
            d = rho(n)
            stack += [d, n // d]
    out = 1
    for p, e in fac.items():
        out *= (p ** (e + 1) - 1) // (p - 1)
    cache[x] = out
    return out


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    return "\n".join(str(sigma(x)) for x in nums[1:1 + nums[0]]) + "\n"


def run(src, dst):
    with open(src) as f:
        text = solve(f.read())
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    with open(dst, "w") as f:
        f.write(text)


def main():
    a = sys.argv[1:]
    if len(a) >= 2:
        run(a[0], a[1])
    elif a and os.path.exists("/input/" + a[0] + ".in"):
        run("/input/" + a[0] + ".in", "/output/" + a[0] + ".out")
    elif a and os.path.isfile(a[0]):
        sys.stdout.write(solve(open(a[0]).read()))
    elif os.path.isdir("/input") and os.listdir("/input"):
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                run("/input/" + name, "/output/" + name[:-3] + ".out")
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
