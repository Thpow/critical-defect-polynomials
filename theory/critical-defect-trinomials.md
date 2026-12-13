# Critical-defect trinomials

## 1. Derivation

Let \(n,a,k,p,m,q\) be nonzero integers with

\[
am^d-p^{d-1}q=kn,
\qquad \gcd(m,p)=1,
\qquad \gcd(ap,n)=1.
\]

Define

\[
F(x)=q-damx^{d-1}+(d-1)apx^d.
\]

The derivative is

\[
F'(x)=-d(d-1)amx^{d-2}+d(d-1)apx^{d-1}
     =d(d-1)ax^{d-2}(px-m).
\]

Therefore \(x=m/p\) is a rational critical point. Substitution gives

\[
F(m/p)
=q-da\frac{m^d}{p^{d-1}}+(d-1)a\frac{m^d}{p^{d-1}}
=q-a\frac{m^d}{p^{d-1}}
=-\frac{kn}{p^{d-1}}.
\]

Because \(\gcd(p,n)=1\), the residue \(r\equiv mp^{-1}\pmod n\) is well-defined.
Since \(F'(r)\equiv0\pmod n\) and \(p^{d-1}F(r)\equiv -kn\equiv0\pmod n\),

\[
F(r)\equiv F'(r)\equiv0\pmod n.
\]

Thus the construction gives an exact modular double root, not merely a modular
simple root.

## 2. Discriminant formula

For the trinomial

\[
F(x)=q-damx^{d-1}+(d-1)apx^d,
\]

the discriminant is

\[
\Delta(F)=(-1)^{d(d-1)/2+1}d^d(d-1)^{d-1}a^{d-1}q^{d-2}kn.
\]

For \(d=3\), this becomes

\[
\Delta(F)=108a^2qkn.
\]

Consequently, divisibility by \(n\) is automatic. This is the central exact
feature of the family.

## 3. Relation to shifted modular geometric progressions

For the cubic case, write

\[
E=am^3-kn=p^2q.
\]

A shifted length-five geometric progression with ratio \(m/p\) modulo \(n\) is

\[
[ap^2,apm,am^2,am^3/p,am^4/p^2]
\]

with the final defective terms interpreted through \(E/p\) and \(mE/p^2\).
The coefficient vector of the cubic

\[
(q,0,-3am,2ap)
\]

is a sparse Jordan/derivative-type modular orthogonal vector for this
progression. The critical-defect presentation collapses the lattice geometry
to the simpler parameter equation \(am^3-p^2q=kn\).

## 4. Height-counting heuristic

Assume \(a,k\) are small and \(p,m,|q|\) are all of order \(n^\delta\). The
number of unstructured parameter triples grows like \(n^{3\delta}\), while the
exact equation has one modular constraint of size about \(n\). The random
counting threshold is therefore

\[
3\delta-1=0,
\qquad \delta=1/3.
\]

This explains why cubic certificates near height \(n^{1/3}\) are plausible.
It is not an existence proof and gives no efficient search algorithm.

For \(d>3\), the same balanced heuristic suggests that exact solutions at the
naive \(n^{1/d}\) target should be sparse. The cubic case is distinguished by
the exact balance of two dominant terms \(m^3\) and \(p^2q\).

## 5. Mordell-curve reformulation

In the cubic case with \(a=1\), multiply

\[
m^3-p^2q=kn
\]

through by powers of \(q\) and set

\[
X=qm,
\qquad
Y=pq^2.
\]

Then

\[
Y^2=X^3-knq^3.
\]

Thus small critical-defect parameters are constrained integral points on a
family of Mordell curves. Equivalently,

\[
X^3-(kn)q^3=Y^2
\]

is a square represented by a linear element in a pure cubic field. This is a
useful reformulation, but current classical integral-point methods do not by
themselves yield a subexponential parameter-generation algorithm.

## 6. Singular modular reduction

Because \(knq^3\equiv0\pmod n\), the Mordell curve degenerates modulo \(n\) to
the cuspidal cubic

\[
Y^2\equiv X^3\pmod n.
\]

Away from singular reduction issues, cuspidal cubics admit a simple additive
parameterization. This connects the construction to simultaneous small modular
power residues and to the small modular geometric-progression problem. It also
helps explain why parameter generation is difficult: efficient general
construction would amount to a new method for finding small structured modular
power pairs.

## 7. Squarefree-index obstruction

Let \(n\) be squarefree and let \(\ell\mid n\) be a large prime not dividing
the fixed degree constant. The discriminant formula gives

\[
v_\ell(\Delta(F))
 =1+v_\ell(a^{d-1}q^{d-2}k).
\]

There are only two possibilities:

1. \(\ell\mid aqk\). Then \(\gcd(aqk,n)\) already exposes \(\ell\).
2. \(\gcd(aqk,n)=1\). Then \(v_\ell(\Delta(F))=1\), so \(\ell\) cannot divide
   the equation-order index, since index divisibility would force at least
   valuation two.

This is a sharp structural obstruction to using the exact trinomial family as
an equation-order-index construction for squarefree inputs. It does not rule
out other uses of controlled modular double roots, nor does it rule out more
general polynomial families in which high discriminant valuation arises by
cancellation rather than by a visibly factored closed form.

## 8. Finite evidence

The machine-readable evidence file contains toy certificates including:

| \(n\) | height | \(\log H/\log n\) | discriminant quotient |
|---:|---:|---:|---:|
| 11021 | 15 | 0.291 | -120 |
| 1022117 | 155 | 0.364 | -616 |
| 100160063 | 467 | 0.334 | 16 |
| 10002200057 | 3219 | 0.351 | -260739 |
| 1000036000099 | 15563 | 0.349 | -434268 |

The larger examples are close to the heuristic cube-root scale, but they were
found by bounded toy scans. They do not prove an asymptotic exponent.

## 9. Open problems

1. **Parameter generation.** Find a non-enumerative or amortized method for
   small solutions of \(am^3-p^2q=kn\).
2. **CM/Mordell structure.** Determine whether the \(j=0\) complex
   multiplication structure of \(Y^2=X^3-knq^3\) can be exploited.
3. **Cancellation families.** Construct low-height modular double-root
   polynomials whose higher discriminant valuation is produced by cancellation
   rather than by explicit small cofactors.
4. **Polynomial-pair quality.** Quantify whether modular double roots improve
   nonlinear polynomial-pair yield after skewness, root properties, and sieve
   cost are included.

## Scope

This is mechanism-level research in computational algebraic number theory. It
is not a proof of a new complete factoring complexity bound and not an attack
on deployed cryptographic systems.
