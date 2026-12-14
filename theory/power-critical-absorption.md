# Power-critical families and discriminant absorption

This note extends the cubic critical-defect construction to higher-degree
critical defects and records a finite obstruction relevant to index-based
factoring research.

## Exact degree-`d` family

For `d >= 4`, define

\[
F(x)=A+c\left((d-1)(d-2)x^d
 -2d(d-2)m x^{d-1}
 +d(d-1)m^2x^{d-2}\right).
\]

Then

\[
F'(x)=c\,d(d-1)(d-2)x^{d-3}(x-m)^2,
\qquad
F(m)=A+2cm^d,
\]

and for an explicit nonzero integer constant \(C_d\),

\[
\operatorname{disc}(F)
 =C_d A^{d-3}c^{d-1}(A+2cm^d)^2.
\]

Therefore

\[
A+2cm^d=kN^t
\quad\Longrightarrow\quad
N^{2t}\mid\operatorname{disc}(F).
\]

Degree four is especially explicit:

\[
F(x)=A+12cm^2x^2-16cmx^3+6cx^4,
\]

\[
F(m)=A+2cm^4,
\qquad
\operatorname{disc}(F)=55296Ac^3(A+2cm^4)^2.
\]

There is also a monic quartic normalization obtained by shifting a critical
point to zero.  If

\[
G(x)=x^4-8Mx^3+18M^2x^2+A,
\]

then

\[
G'(x)=4x(x-3M)^2,
\qquad
G(3M)=A+27M^4,
\]

\[
G(y+3M)=y^4+4My^3+(A+27M^4),
\]

and

\[
\operatorname{disc}(G)=256A(A+27M^4)^2.
\]

## Absorption certificate

Discriminant divisibility is not the same as equation-order index
divisibility.  For the synthetic semiprime

\[
N=100160063=10007\cdot10009,
\]

the degree-four parameters

\[
(c,m,A,k)=(9,79,18983,7)
\]

satisfy `A+2cm^4=kN`, so \(N^2\) divides the equation discriminant.  PARI/GP
computes the corresponding field discriminant and shows that both hidden
primes are also squared in the **field** discriminant.  The equation-order
index is only `27`, with no hidden-prime divisor.

The exact reproducibility script is `tools/check_power_absorption.gp`; the
recorded output is `evidence/power-absorption-gp.txt`.

Interpretation: the construction creates real ramification, but in this
example that ramification is absorbed by the field rather than appearing as a
nonmaximal equation order.  This is a useful negative certificate because it
rules out treating \(N^2\mid\operatorname{disc}(F)\) as sufficient.

## No-leak cap for first-power critical values

If `A+2cm^d=kN` and \(\gcd(k,N)=1\), each hidden prime divides the critical
value only once.  The squared discriminant factor therefore contributes
exactly exponent two per hidden prime.  If exactly one hidden prime divides `k`, then
\(\gcd(k,N)\) already exposes that factor.  Full divisibility `N | k` does
not expose a proper factor, but raises the construction congruence to a
higher power and is the hard escape case.  Thus the low-height first-power
version is capped at exponent two unless the higher-power construction is
solved.

For degree four, a triple local root can already account for two units of tame
field-discriminant ramification.  The exponent is therefore absorbable exactly
as in the certificate.

A possible escape would need mixed or nonlinear critical collisions that raise
equation-discriminant valuation without exposing a proper factor through a
visible gcd, or a genuine fractional/nonmaximal-order mechanism.  None is
established here.

## Counting obstruction

Let `H` bound the coefficient height.  In the family above, the coefficient
monomial `c m^2` must itself be at most `H`, so the number of weighted
`(c,m)` pairs is only about `H` up to logarithmic factors.  For a congruence
modulo `N^t`, each pair has probability about `H/N^t` of permitting a
constant term in `[-H,H]`.  The exponent-only expectation is therefore
`H^2/N^t`, giving a generic counting threshold `H>N^{t/2}`.  For the quartic
Dedekind escape (`t=2`) this is already linear in `N` unless additional
independent additive terms or nonlinear cancellation are introduced.

## Exact Dedekind test in the monic normalization

Write the shifted monic quartic as

\[
G(y)=y^4+4My^3+C,
\qquad C=A+27M^4.
\]

Let `r` be an odd prime not dividing `M`, and suppose `r | C`.  Then

\[
G(y)\equiv y^3(y+4M)\pmod r.
\]

In Dedekind's criterion one may take `g=y(y+4M)`, `h=y^2`, and
`gh-G=-C`.  The auxiliary polynomial is therefore the constant `t=-C/r`.
If `v_r(C)=1`, that constant is nonzero modulo `r` and the equation order is
locally maximal at `r`.  If `v_r(C)>=2`, it vanishes and `y` becomes a common
Dedekind factor, giving nonmaximality (under the standard separability
hypotheses).  Thus the needed object is higher critical-value valuation, not
mere discriminant divisibility.

## Scope

This is a mechanism-level result and obstruction.  It is not a factoring
algorithm, does not improve a proved complexity bound, and has no RSA/ECC/SHA
consequence.
