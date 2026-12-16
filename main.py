"""Sum of divisors for up to 128 integers below 2^62.

Deterministic Miller-Rabin for 64-bit integers, trial division by
small odd numbers, a perfect-square shortcut, and Pollard's rho
with Brent's cycle search and batched gcd for the hard remainder.
"""
import os
import sys
from math import gcd, isqrt

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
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
    """Return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = 128 if r - k > 128 else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    factors = []
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        s = isqrt(m)
        if s * s == m:
            stack.append(s)
            stack.append(s)
            continue
        p = 2
        while p < 200 and p * p <= m:
            while m % p == 0:
                factors.append(p)
                m //= p
            p += 1 if p == 2 else 2
        if m == 1:
            continue
        s = isqrt(m)
        if s * s == m:
            stack.append(s)
            stack.append(s)
        elif is_prime(m):
            factors.append(m)
        else:
            d = rho(m)
            stack.append(d)
            stack.append(m // d)
    factors.sort()
    out = 1
    i = 0
    while i < len(factors):
        p = factors[i]
        e = 0
        while i < len(factors) and factors[i] == p:
            i += 1
            e += 1
        out *= (p ** (e + 1) - 1) // (p - 1)
    return out


def main():
    try:
        name = [f for f in os.listdir("/input") if f.endswith(".in")][0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out_path = "/output/" + name[:-3] + ".out"
    except (OSError, IndexError):
        data = sys.stdin.buffer.read()
        out_path = None
    nums = list(map(int, data.split()))
    cache = {}
    answers = []
    for x in nums[1:1 + nums[0]]:
        if x not in cache:
            cache[x] = str(sigma(x))
        answers.append(cache[x])
    text = "\n".join(answers) + "\n"
    if out_path:
        with open(out_path, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
