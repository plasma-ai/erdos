---
name: diophantine_problems/kearney_2026_open_math_agents/evidence/verify/statement_fidelity/report
title: "Problem 935 — Statement fidelity of the powerful part of a product"
desc: |
  Review for Problem 935. The three statements concern the powerful part of
  the entire product.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:35:23Z
---

# Problem 935 — Statement fidelity of the powerful part of a product

***

## Subject and independence

Independent mathematical statement reviewer (GPT-6). The subject was frozen
2026-12-22 at 02:23 UTC and examined on 2026-12-22 beginning at 02:24 UTC.
I tried to refute the match between all three targets of registry
`PALOMAR-2026-12-18-000130-v1`, archive member `Challenge.lean`, and the
supplied Statement, Claim and result sections `erdos_935_parts_i`,
`erdos_935_parts_ii` and `erdos_935_parts_iii`. The interval length is
$\ell+1$ and $\ell$ is fixed in each assertion.

I reviewed in a fresh context with no part in authorship, collaboration or
previous use of these results. The allowed and actual reading was
`verification.md`, `subject.md` and `Challenge.lean` for each of Problems
725, 935 and 936. Only the Problem 935 text supplies mathematical inputs
here. I used the supplied frozen text unchanged. No prior judgments, author
discussions, proof files, outside searches or other substantive
communications entered the review.

## Restatement

For positive integers $n$ and integral $\ell\ge1$, write
$$
M_{n,\ell}=\prod_{j=0}^{\ell}(n+j),\qquad
D_{n,\ell}=\prod_{p\ \mathrm{prime},\ v_p(M_{n,\ell})\ge2}
p^{v_p(M_{n,\ell})}.
$$
Here $v_p$ is the exponent in prime factorization. In namespace
`Erdos935.erdos_935.parts` the three declarations say the following.

1. `i` (lines 26–27). For every real $\varepsilon>0$ and every integer
   $\ell\ge1$ there is a threshold $N$ such that every integer $n\ge N$
   satisfies $D_{n,\ell}<n^{2+\varepsilon}$.
2. `ii` (lines 30–31). For every integer $\ell\ge2$, every real $C$ and
   every positive integer $N$, some integer $n\ge N$ satisfies
   $D_{n,\ell}>Cn^2$.
3. `iii` (lines 34–36). For every integer $\ell\ge2$ and every real
   $\delta>0$ there is a threshold $N$ such that every integer $n\ge N$
   satisfies $|D_{n,\ell}/n^{\ell+1}|<\delta$.

Thresholds may always be taken positive. The second assertion is about
arbitrarily late exceedances. The first and third require all terms of a tail.

## Weakest steps

1. **The divisor belongs to the whole product.** In every target,
   `Finset.Icc n (n + ℓ)` includes both endpoints and has precisely the
   distinct elements $n+j$ for $0\le j\le\ell$. The product is formed
   before applying `Erdos367.B` (lines 20–21). For $M>0$ the support of
   $M$'s factorization consists of its prime divisors with exponents
   $v_p(M)$. The filter with $r=2$ includes equality, and the power uses
   the full exponent. The resulting integer divides $M$ and is powerful.
   Every powerful divisor of $M$ has exponent zero at every excluded
   prime and exponent at most $v_p(M)$ elsewhere. It therefore divides
   this integer, proving the "largest powerful divisor" reading of parts
   ii and iii. An empty product contributes one.

2. **The exponents and limits have the right types.** Each numerator is
   formed in the naturals and cast to the reals. In `i` the base is real
   and the real $\varepsilon$ makes $2+\varepsilon$ a real exponent, with
   no rounding. The bound is strict. In `ii` the real constant multiplies
   the square of the real base. In `iii` the whole natural number
   $\ell+1$ is the exponent, the division is real and the target is the
   real neighborhood filter at zero. Thus the third assertion controls the
   whole sequence for each fixed $\ell$, including $\ell=2$.

3. **Initial indices and fixed parameters.** Natural numbers with the
   stated lower bounds on $\ell$ give precisely the required integers.
   Positive integers form a tail of the naturals and of the integers.
   Although $n=0$ makes the product zero and the last denominator vanish,
   increasing any threshold to at least one preserves every eventual
   assertion and every arbitrarily-late witness condition. No convention
   for the powerful part of zero is needed. The lower bounds on $\ell$
   precede the filters. No assertion lets $\ell$ grow with $n$.

## Strongest attack

I tried to make `ii` true with a finite limsup by exploiting the distinction
between one large value and arbitrarily late large values. For fixed
$\ell,C$, `∃ᶠ` at natural `atTop` negates eventual failure. It excludes a
tail on which $D_{n,\ell}\le Cn^2$. On positive indices this is precisely
the exclusion of a tail bounded by $C$ in the ratio $D_{n,\ell}/n^2$.
Since $C$ ranges over every real number, each tail has supremum $+\infty$
in the extended reals. Their infimum, the limsup, is $+\infty$.
Conversely, even one tail bounded by any real $C$ would force the limsup
to be at most $C$. This also rules out a spurious witness at zero. The
target requires neither a positive density of witnesses nor eventual
divergence of the ratio.

A separate attack on all three parts used $n=2,\ell=2$. The product
$2\cdot3\cdot4=24$ has powerful part $8$. Applying the operation to each
factor separately gives $4$, and retaining only a square from the exponent
three also gives $4$. Both errors are excluded by the argument order and
exponent in `B`. At $n=3,\ell=1$ the product $12$ tests the cutoff
exactly at exponent two, which contributes $4$. These examples distinguish
the conventions. The factorization argument above covers general inputs.

## Checklist

- **Quantifiers and scope — sound.** The lower bounds are respectively
  $1,2,2$. Parts i and iii have no density exceptions. Part ii gives
  witnesses beyond every threshold.
- **Circularity — absent in the comparison.** Unfolding the filters and
  factoring a positive integer use none of the conjectured bounds. No
  termination or induction assumption enters.
- **Model and convention changes — sound.** Each target takes the full
  powerful divisor of the inclusive product. There is no averaging,
  square truncation or replacement by separate divisors.
- **Finite and statistical overreach — absent.** The examples test
  alternative interpretations only. No limit rests on samples or estimates.
- **Uniformity — sound.** The first threshold may depend on $\varepsilon$
  and $\ell$, the second witness on $\ell,C,N$, and the third threshold on
  $\ell,\delta$. No interchange of limits or uniform bound in $\ell$ is used.
- **Extremal conclusions — sound.** Divisibility gives the largest positive
  powerful divisor. Unboundedness of each tail is tested on the exact
  $n^2$ scale. No term must attain infinity.
- **Consequences and composition — sound.** Each result section has its own
  target. As a consistency check, `i` with $\varepsilon=1/2$ would bound
  the nonnegative ratio of `iii` eventually by $n^{3/2-\ell}\le n^{-1/2}$
  for $\ell\ge2$. The identification of `iii` needs no such deduction.
- **Computation — inapplicable.** The comparison uses exact elementary
  arithmetic and definitions. There are no numerical enclosures, executable
  tests or failure thresholds.
- **Reproduction — inapplicable.** No rerun claim, cached check or
  computational result supports the comparison.
- **Source and verdict fidelity — confined to the supplied text.** All three
  result sections, the Claim and the problem's questions correspond in the
  order stated. No previous ruling is used.

## Premises and limits

The reading assumes the standard meanings of natural factorization, interval
products, real powers, filters and real neighborhoods. The local definition
`Erdos367.B` is given in full. Its name creates no dependency on a theorem
about another problem. No local claim, external theorem or sibling review is
consumed as an established premise, so no standing check or acceptance order
is needed. I checked only the supplied statements. Original sources, imported
modules, solution files, build configuration, proof terms and replay results
were outside the read set. The comparison does not certify that any proof
establishes these types.

## Verdict

**refutation-failed** for each of `Erdos935.erdos_935.parts.i`,
`Erdos935.erdos_935.parts.ii` and `Erdos935.erdos_935.parts.iii`.
Taken together the statements give full affirmative answers to all three
questions of Problem 935 under the stated fixed-$\ell$ convention.
