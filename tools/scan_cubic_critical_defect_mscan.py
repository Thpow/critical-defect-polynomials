"""Cubic critical-defect scan by square divisors of m^3-kN.

This scanner is still asymptotically enumerative, but for toy and moderate
experiments it is much faster than scanning moduli p directly.  For each m and
k it factors E=m^3-kN, enumerates square divisors p^2|E, and verifies the exact
critical-defect certificate.

Usage:
    python3 tools/scan_cubic_critical_defect_mscan.py N MMAX KMAX
"""

import math
import sys

import sympy as sp

try:
    from sage.all import PolynomialRing, QQ

    RX = PolynomialRing(QQ, "x")
    X = RX.gen()
except ImportError:  # sympy-only fallback; slower but sufficient for toy scans
    RX = None
    X = sp.symbols("x")


def square_divisors(num):
    factors = sp.factorint(abs(num))
    out = [1]
    for prime, exponent in factors.items():
        additions = []
        for current in out:
            for j in range(1, exponent // 2 + 1):
                additions.append(current * prime**j)
        out.extend(additions)
    return out


def certificate(n, k, p, m, q):
    if math.gcd(p, n) != 1 or math.gcd(m, p) != 1:
        return None
    coeffs = [q, 0, -3 * m, 2 * p]
    content = 0
    for value in coeffs:
        content = math.gcd(content, abs(value))
    coeffs = [value // content for value in coeffs]
    if coeffs[-1] < 0:
        coeffs = [-value for value in coeffs]
    f = sum(coeffs[i] * X**i for i in range(4))
    if RX is not None:
        irreducible = bool(f.is_irreducible())
        disc = int(f.discriminant())
    else:
        irreducible = bool(sp.Poly(f, X).is_irreducible)
        disc = int(sp.discriminant(f, X))
    if not irreducible:
        return None
    if disc == 0 or disc % n:
        return None
    r = (m * pow(p, -1, n)) % n
    fv = sum(coeffs[i] * pow(r, i, n) for i in range(4)) % n
    dfv = sum(i * coeffs[i] * pow(r, i - 1, n) for i in range(1, 4)) % n
    if fv or dfv:
        return None
    return {
        "n": n,
        "a": 1,
        "k": k,
        "p": p,
        "m": m,
        "q": q,
        "content": content,
        "coefficients": coeffs,
        "height": max(abs(value) for value in coeffs),
        "discriminant": disc,
        "discriminant_quotient": disc // n,
        "root": r,
    }


def scan(n, mmax, kmax):
    best = []
    tested = 0
    for m in range(2, mmax + 1):
        cube = m**3
        for k in range(1, kmax + 1):
            error = cube - k * n
            if error == 0:
                continue
            tested += 1
            for p in square_divisors(error):
                if p < 2 or error % (p * p):
                    continue
                cert = certificate(n, k, p, m, error // (p * p))
                if cert is not None:
                    best.append(cert)
    best.sort(key=lambda cert: cert["height"])
    return best, tested


if __name__ == "__main__":
    n, mmax, kmax = map(int, sys.argv[1:4])
    best, tested = scan(n, mmax, kmax)
    print("n", n, "mmax", mmax, "kmax", kmax, "tested", tested, "hits", len(best))
    for cert in best[:20]:
        print(
            "H", cert["height"],
            "coeffs", cert["coefficients"],
            "k,p,m,q", (cert["k"], cert["p"], cert["m"], cert["q"]),
            "root", cert["root"],
            "D/n", cert["discriminant_quotient"],
        )
