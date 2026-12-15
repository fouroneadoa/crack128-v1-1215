import os
from math import gcd, isqrt


def _sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0] = bs[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if bs[i]:
            step = i
            start = i * i
            bs[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return [i for i in range(2, limit + 1) if bs[i]]


_PRIMES_4000 = _sieve(4000)
_PRIMES_1000 = [p for p in _PRIMES_4000 if p < 1000]

_PRIMORIAL = 1
for _p in _PRIMES_1000:
    _PRIMORIAL *= _p


def _pminus1_exponent(bound):
    e = 1
    for p in _PRIMES_4000:
        if p > bound:
            break
        pe = p
        while pe * p <= bound:
            pe *= p
        e *= pe
    return e


_EXP_4000 = _pminus1_exponent(4000)
_EXP_500 = _pminus1_exponent(500)

_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def _is_prime(n):
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d & 1 == 0:
        d >>= 1
        s += 1
    for a in _MR_BASES:
        a %= n
        if a == 0:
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


def _brent(n):
    if n & 1 == 0:
        return 2
    _gcd = gcd
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        ys = 2
        x = 2
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = _gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = _gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def _split(m):
    if m.bit_length() >= 40:
        g = gcd(pow(2, _EXP_4000, m) - 1, m)
        if 1 < g < m:
            return g
        if g == m:
            g = gcd(pow(2, _EXP_500, m) - 1, m)
            if 1 < g < m:
                return g
    return _brent(m)


def _factorize(x):
    n = x
    out = []
    g = gcd(n, _PRIMORIAL)
    if g > 1:
        for p in _PRIMES_1000:
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    break
    if n == 1:
        return out
    if n < 1000000:
        out.append(n)
        out.sort()
        return out
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        if _is_prime(m):
            out.append(m)
            continue
        d = _split(m)
        stack.append(d)
        stack.append(m // d)
    out.sort()
    return out


def _check_factors(x, factors):
    prod = 1
    prev = 0
    for f in factors:
        if f < prev or f < 2:
            raise ValueError("factors out of order")
        prev = f
        prod *= f
    if prod != x:
        raise ValueError("factors do not multiply back to input")


def _parse_values(data):
    if not data:
        return []
    count = int(data[0])
    if count < 0:
        raise ValueError("negative count")
    tokens = data[1:1 + count]
    if len(tokens) < count:
        raise ValueError("input truncated")
    values = [int(tok) for tok in tokens]
    for x in values:
        if x < 2:
            raise ValueError("input below 2")
    return values


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    names.sort()
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    values = _parse_values(data)
    cache = {}
    lines = []
    for x in values:
        line = cache.get(x)
        if line is None:
            factors = _factorize(x)
            _check_factors(x, factors)
            line = " ".join(map(str, factors))
            cache[x] = line
        lines.append(line)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUT_DIR") or "/output")
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3]
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write("\n".join(lines))
        if lines:
            fh.write("\n")


if __name__ == "__main__":
    main()
