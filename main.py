import os
import sys
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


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
        if g == n:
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
    n = list(map(int, data.split()))
    return "".join(str(sigma(x)) + "\n" for x in n[1:1 + n[0]]) if n else ""


def run(src, dst):
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    open(dst, "w").write(solve(open(src).read()))


def main():
    a = sys.argv[1:]
    if a and os.path.exists("/input/" + a[0] + ".in"):
        run("/input/" + a[0] + ".in", "/output/" + a[0] + ".out")
    elif os.path.isdir("/input") and os.listdir("/input"):
        for f in sorted(os.listdir("/input")):
            if f.endswith(".in"):
                run("/input/" + f, "/output/" + f[:-3] + ".out")
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
