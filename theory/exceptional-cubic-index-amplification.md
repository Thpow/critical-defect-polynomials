# Exceptional-cubic index amplification

## Research question

Can an exceptional cubic regime (`p | S`, including the triple-root/binomial
case) produce equation-order index divisibility with only first-power hidden
discriminant divisibility, or does it merely replace the discriminant target
by an equally hard covariant-valuation target?

## Exact exceptional criterion

Write the depressed cubic as

```math
g(y)=y^3+By+C,
\qquad S=3B,\quad T=27C.
```

For `p>3`, the exceptional ramified regime has `p | S`; after reduction
`g(y)\equiv y^3 \pmod p`. Dedekind's criterion uses `g_1=y`, `h=y^2`, and
the auxiliary polynomial

```math
\delta(y)=\frac{y^3-g(y)}{p}=-\frac{B}{p}y-\frac{C}{p}.
```

For the repeated factor `y`, local maximality fails exactly when `y | delta`
modulo `p`, i.e. when `p^2 | C`. Since `p>3`, this is equivalently

```math
\boxed{p\mid [O_K:\mathbf Z[\alpha]]
      \Longleftrightarrow p^2\mid T}
```

in the exceptional triple-root regime.

This is different from the nonexceptional double-root criterion validated
earlier: there `p^2 | disc(g)` can already imply index divisibility. In the
exceptional regime, `p^2 | disc(g)` can be absorbed into field ramification;
the index requires the **higher covariant valuation** `v_p(T)>=2`.

## Discriminant valuation comparison

Since

```math
\operatorname{disc}(g)=-4B^3-27C^2
 =-\frac{4S^3}{27}-\frac{T^2}{27},
```

exceptional ramification can produce `v_p(disc)=2` already when
`v_p(T)=1`. The index does not appear until `v_p(T)>=2`. Thus the
exceptional regime does not amplify first-power `T` divisibility into index;
it simply exposes a different required valuation.

## Exact finite evidence

`tools/check_exceptional_cubic_index.sage` writes
`evidence/exceptional-cubic-index.json`. Examples include:

- `x^3+7x+7`: `v_7(T)=1`, `v_7(disc)=2`, index squared `1`;
- `x^3+7x+49`: `v_7(T)=2`, `v_7(disc)=3`, index squared `7^2`;
- `x^3+11x+11` versus `x^3+11x+121`: same pattern;
- pure cubics `x^3+13` versus `x^3+169`: `v_13(T)=1` gives no `13`-index,
  while `v_13(T)=2` gives index squared `13^2`.

All six finite certificates agree with the criterion.

## Consequence for critical-defect cubics

This closes one plausible amplification route. To exploit the exceptional
regime without leaking a factor through `gcd(S,N)`, one must arrange either
`S=0` exactly or both hidden primes dividing `S`. The index condition then
still requires hidden asymmetric valuation in `T`. For the pure-cubic case
`g=y^3+C`, this means `v_p(C)>=2` at a hidden prime; multiplying `C` by a
public square cannot create that asymmetry, and making `C` divisible by `N`
leaves both hidden primes at the same valuation. Any asymmetric `C` already
contains the factor information being sought.

Therefore exceptional-cubic index amplification is not a lower-height escape
from the hidden-divisor problem. The viable direct-factoring formulation
remains asymmetric covariant/discriminant valuation, not an exceptional-regime
shortcut.

## Status

Exact criterion plus finite verification. No improved factoring bound, no
RSA/SHA consequence, and no evidence that critical-defect cubics can enter a
useful exceptional regime without solving an equivalent hidden-valuation
problem.
