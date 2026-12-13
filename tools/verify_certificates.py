"""Verify the finite critical-defect certificates in evidence/.

Requires only sympy.  Run from the repository root:

    python3 tools/verify_certificates.py
"""

import functools
import json
import math
from pathlib import Path

import sympy as sp

X = sp.symbols("x")


def evaluate_mod(coeffs, x, modulus):
    return sum(c * pow(x, i, modulus) for i, c in enumerate(coeffs)) % modulus


def verify(cert):
    n = cert["N"]
    coeffs = cert["primitive_coefficients_ascending"]
    root = cert["root_mod_N"]
    poly = sum(c * X**i for i, c in enumerate(coeffs))
    derivative = [i * coeffs[i] for i in range(1, len(coeffs))]
    disc = int(sp.discriminant(poly, X))
    checks = {
        "n": n,
        "irreducible_over_Q": bool(sp.Poly(poly, X).is_irreducible),
        "root_congruence": evaluate_mod(coeffs, root, n) == 0,
        "derivative_congruence": evaluate_mod(derivative, root, n) == 0,
        "discriminant_matches": disc == cert["discriminant"],
        "discriminant_divisible_by_n": disc % n == 0,
        "recorded_height_correct": max(map(abs, coeffs)) == cert["height"],
        "primitive_content_one": functools.reduce(math.gcd, map(abs, coeffs)) == 1,
    }
    checks["passes"] = all(
        value for key, value in checks.items() if key not in {"n"}
    )
    return checks


def main():
    path = Path(__file__).resolve().parents[1] / "evidence" / "cubic-critical-defect.json"
    data = json.loads(path.read_text())
    results = [verify(cert) for cert in data["certificates"]]
    for result in results:
        status = "PASS" if result["passes"] else "FAIL"
        print(status, "n=", result["n"], "details=", result)
    if not all(result["passes"] for result in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
