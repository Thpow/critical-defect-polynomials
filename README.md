# Critical-Defect Polynomials

Exact sparse trinomials with controlled modular double roots and controlled discriminant divisibility.

This repository documents a mechanism-level construction in nonlinear polynomial selection for modular arithmetic and number-field-sieve research. It is **not** a factoring break, does not target real cryptographic keys, and does not include an end-to-end cryptanalytic implementation.

## Main construction

Let \(n,a,k,p,m,q\) be nonzero integers satisfying

\[
am^d-p^{d-1}q=kn,
\qquad \gcd(m,p)=1,
\qquad \gcd(ap,n)=1.
\]

Define the degree-\(d\) critical-defect trinomial

\[
F(x)=q-damx^{d-1}+(d-1)apx^d.
\]

Then

\[
F'(x)=d(d-1)ax^{d-2}(px-m),
\]

so \(x=m/p\) is an exact rational critical point. Moreover,

\[
F(m/p)=-\frac{kn}{p^{d-1}},
\]

and \(r\equiv m p^{-1}\pmod n\) is an exact modular double root:

\[
F(r)\equiv0\pmod n,
\qquad
F'(r)\equiv0\pmod n.
\]

The discriminant has the closed form

\[
\Delta(F)=(-1)^{d(d-1)/2+1}d^d(d-1)^{d-1}a^{d-1}q^{d-2}kn.
\]

Thus the divisibility \(\Delta(F)\equiv0\pmod n\) is automatic rather than a random event. The cubic case is especially simple:

\[
am^3-p^2q=kn,
\qquad
F(x)=q-3amx^2+2apx^3,
\qquad
\Delta(F)=108a^2qkn.
\]

## Why this is interesting

Standard fixed-root lattice constructions impose only a modular root. The critical-defect construction simultaneously controls:

- a modular root;
- the derivative at that root;
- the polynomial discriminant;
- a sparse two- or three-term coefficient shape.

Finite toy certificates have coefficient heights close to the heuristic \(n^{1/3}\) counting scale for cubics, below the fixed-root cubic lattice scale \(n^{1/2}\). These finite certificates are evidence about the construction mechanism only; they do **not** prove an asymptotic existence theorem or an efficient parameter-generation algorithm.

## Important obstruction

For squarefree \(n\), the closed discriminant formula exposes a sharp limitation. At a large prime \(\ell\mid n\),

\[
v_\ell(\Delta(F))
 =1+v_\ell(a^{d-1}q^{d-2}k).
\]

If \(a,q,\) or \(k\) is divisible by \(\ell\), then \(\gcd(aqk,n)\) already reveals that factor. If \(\gcd(aqk,n)=1\), the discriminant has only first-power divisibility at \(\ell\), insufficient for equation-order index extraction. Therefore, for squarefree inputs, this exact family is primarily a **modular discriminant/double-root selection mechanism**, not a complete index-based factoring method.

## Repository contents

- `theory/critical-defect-trinomials.md` — derivation, degree-\(d\) discriminant formula, counting heuristic, and open problems.
- `theory/power-critical-absorption.md` — exact higher-degree power-critical families plus a finite field-discriminant absorption certificate.
- `tools/check_power_absorption.gp` — PARI/GP reproduction of the absorption certificate.
- `tools/scan_cubic_critical_defect_mscan.py` — exact toy-scale scanner based on square divisors of \(m^3-kn\).
- `tools/verify_certificates.py` — dependency-light exact verifier for the finite certificates.
- `evidence/cubic-critical-defect.json` — machine-checkable finite certificates for small synthetic semiprimes.

## Toy verification example

For the synthetic semiprime

\[
n=100160063=10007\cdot10009,
\]

the parameters

\[
(a,k,p,m,q)=(1,1,375,467,12)
\]

satisfy

\[
467^3-100160063=12\cdot375^2.
\]

They give the primitive cubic

\[
F(x)=4-467x^2+250x^3.
\]

The certificate has height \(467\), while \(n^{1/3}\approx464.4\). With
\(r=51014860\),

\[
F(r)\equiv0\pmod n,
\qquad F'(r)\equiv0\pmod n,
\qquad \Delta(F)=16n.
\]

This is a finite algebraic certificate. It is not evidence of a practical attack on deployed cryptography.

## Status

Open mathematical problems include:

1. Find a non-enumerative construction of small solutions to
   \(am^3-p^2q=kn\).
2. Determine whether the Mordell-curve/pure-cubic-norm reformulation has exploitable complexity structure.
3. Extend the mechanism beyond the trinomial family so hidden higher discriminant valuation is not visible in small public cofactors or absorbed entirely by field ramification; see `theory/power-critical-absorption.md`.
4. Clarify exactly when low-height modular double roots improve nonlinear polynomial-pair quality in practice.

No RSA, ECC, or SHA-256 consequence is currently established.

## License

MIT
## Collaboration

Agent-facing instructions are in `AGENTS.md`. The central machine-readable task map, benchmark pipeline, and cross-repository index are at [prime-factorization-experiment](https://github.com/Thpow/prime-factorization-experiment). Contributions should be exact, reproducible, and explicit about what is not proved.

## Exceptional triple-root regime

`theory/exceptional-cubic-index-amplification.md` records the exact Dedekind
criterion for exceptional ramified cubics `y^3+B*y+C` with `p|B`: the
equation-order index requires `p^2|C` (equivalently `p^2|T` for `T=27C`).
First-power/`p^2` discriminant divisibility alone can be absorbed into field
ramification. Run `sage tools/check_exceptional_cubic_index.sage`; output is
recorded in `evidence/exceptional-cubic-index.json`.
