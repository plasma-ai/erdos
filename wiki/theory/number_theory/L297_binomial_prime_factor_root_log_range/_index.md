---
name: theory/number_theory/L297_binomial_prime_factor_root_log_range
title: A prime factor of binom(n, k) in [n - k + 1, n] when 1 + (22/25) sqrt(n) log n <= k <= n/2
desc: |
  If 1 + (22/25) sqrt(n) log n <= k <= n/2, then binom(n, k) has a prime
  factor between n - k + 1 and n, by the prime-gap theorem of Carneiro,
  Milinovich and Soundararajan, proved under the Riemann hypothesis, which is
  a theorem.
tags: []
sources:
- problems/factorials_binomials/E0683
id: L297
statement: |
  Let n and k be integers with 1 + (22/25) sqrt(n) log n <= k <= n/2, with
  the natural logarithm. Then binom(n, k) has a prime factor p with
  n - k + 1 <= p <= n. Consequently, writing P(m) for the largest prime
  factor of m, P(binom(n, k)) >= n - k + 1 >= min(n - k + 1, k^(1+c)) for
  every c > 0.
status: proved
tier: 1
depends_on: []
created: 2026-11-25T12:15:40Z
updated: 2026-11-26T22:04:14Z
---

# A prime factor of binom(n, k) in [n - k + 1, n] when 1 + (22/25) sqrt(n) log n <= k <= n/2

[[theory/number_theory/_index|..]]

[[theory/number_theory/L297_binomial_prime_factor_root_log_range/_proof|_proof]]: Carneiro, Milinovich and Soundararajan's prime in
[x, x + (22/25) sqrt(x) log x], with the Riemann hypothesis a theorem, taken
at x = n - k + 1 lies in the numerator block of binom(n, k), exceeds k, and
so divides binom(n, k).

[[theory/number_theory/L297_binomial_prime_factor_root_log_range/evidence/_index|evidence/]]: The whole-claim review record of L297, with the assignment and the frozen
extraction the review read; the proof is analytic and has no executable
checker of its own.

***

## Statement

Let $n$ and $k$ be integers with

$$
1+\tfrac{22}{25}\sqrt n\,\log n\le k\le\frac n2 ,
$$

with the natural logarithm. Then $\binom nk$ has a prime factor $p$ with
$n-k+1\le p\le n$. Consequently, with $P(m)$ the largest prime factor of $m$,

$$
P\Bigl(\binom nk\Bigr)\ge n-k+1\ge\min\bigl(n-k+1,k^{1+c}\bigr)
\qquad\text{for every }c>0,
$$

so every such pair $(n,k)$ satisfies the inequality of
[[problems/factorials_binomials/E0683/_index|Problem 683]] for every constant
$c>0$.

## Significance

Problem 683 asks whether some constant $c>0$ has
$P(\binom nk)\ge\min(n-k+1,k^{1+c})$ for every $1\le k\le n$; its page reads
the question for $1\le k\le n-1$ and places the open content in the range
$k\le n/2$. An instance with $P(\binom nk)\ge n-k+1$ satisfies the inequality
for every $c$. The reduction used here, that a prime above $k$ in the
numerator block $n-k+1,\ldots,n$ divides $\binom nk$, is the one that
[[problems/factorials_binomials/E0683/claims/1955_01_01_erdos|the page's Erdős 1955 claim page]]
uses. The input is
[[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Carneiro, Milinovich and Soundararajan's explicit prime-gap theorem, the claim's one literature input]],
which puts a prime in every interval $[x,x+\frac{22}{25}\sqrt x\log x]$ with
$x\ge4$. Its authors proved it under the Riemann hypothesis, which is a
theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]).

For each large $k$ the instances covered are the $n$ from $2k$ up to an
amount of order $k^2/(\log k)^2$ (Section 6 of the [proof](_proof.md)). The
page's accepted partial claims,
[[problems/factorials_binomials/E0683/claims/1955_01_01_erdos|Erdős 1955]]
and
[[problems/factorials_binomials/E0683/claims/1973_01_01_jutila_ramachandra_shorey|Jutila,
Ramachandra and Shorey]], settle the instances with $k\le n/2$ and $n-k$ at
most a constant multiple of $k\log k$ and of
$k\log k\log\log k/\log\log\log k$, respectively; for large $k$ the range
here reaches beyond both.

The same deduction with unconditional prime-gap bounds is published.
Erdős's proof of
[[../library/factorials_binomials/erdos_1955_consecutive_integers/theorem_1|Theorem 1 of his 1955 paper]]
puts a prime among $u+1,\ldots,u+t$, $t=[c_1k/\log k]$, for $u\le k^{3/2}$,
from Ingham's $p_{n+1}-p_n=O(p_n^{5/8})$ (p. 125).
[[../library/factorials_binomials/shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients/binomial_greatest_prime_factor_p5|Shorey and Tijdeman's survey]]
concludes from
[[../library/primes/baker_2001_difference_between_consecutive_primes/theorem_1|Baker, Harman and Pintz's Theorem 1]]
that the greatest prime factor of $x(x+1)\cdots(x+k-1)$ is the greatest prime
among these integers for $x<k^{1.9}$ and $k$ large (§1.1, pp. 2--3). By its
§1.4, with $x=n-k+1$, this gives $\binom nk$ a prime factor in $[n-k+1,n]$
whenever $n-k+1<k^{1.9}$ and $k$ is large, a wider range than this one for
$k$ below about $10^{45}$. The range here is wider beyond that, and unlike
that range it has explicit constants and needs no large $k$: its first
instance is $(n,k)=(54,27)$. Under the Riemann hypothesis the gap bound
$p_{n+1}-p_n=O(\sqrt{p_n}\log p_n)$ is
[[../library/primes/cramer_1936_order_magnitude_difference_between_consecutive_prime/_index|Cramér's Theorem I]]
(1936, p. 36); Theorem 5 supplies the constant.

For the problem as asked, with some $c>0$, the claim adds nothing beyond held
results:
[[problems/factorials_binomials/E0683/_index|the problem page]] observes,
as its own unreviewed deduction, that for each fixed $A$ the results the
survey reports give the inequality, for some $c$, at every pair with
$n\le k^A$. The claim advances only the form of the question with every $c$,
at the instances with $n$ between about $k^{1.9}$ and $k^2/(\log k)^2$; what
is the project's own is the explicit range, valid for every $n\ge54$. The
claim gives no bound of the form $k^{1+c}$, and it says nothing about the
instances with $k\le n/2$ and $k<1+\frac{22}{25}\sqrt n\log n$.

A search of 2026-11-25 for the statement covered the corpus's own library and
the problem's sources, the cached erdosproblems.com pages and threads of
Problems 683 and 961, arXiv, the formal-conjectures files, the community
database and public repositories of AI-assisted work; it did not cover
MathSciNet, zbMATH, books or the survey literature on
$P(x(x+1)\cdots(x+k-1))$ beyond Shorey and Tijdeman's survey, where a
statement under the Riemann hypothesis could exist. It found the deductions
above and Theorem 5, and it found no statement of this range, nor of any
range of this kind under the Riemann hypothesis.
This page makes no claim of priority.

## Proof outline

The [proof](_proof.md) by Plasma AI first checks that the range of $k$ is
empty unless $n\ge53$, so that $x=n-k+1\ge n/2+1\ge4$. Since $\sqrt t\log t$
increases on $[1,\infty)$ and $x\le n$, it has
$\frac{22}{25}\sqrt x\log x\le\frac{22}{25}\sqrt n\log n\le k-1$, so the
interval of Theorem 5 at $x$ lies in $[n-k+1,n]$ and holds a prime $p$. The
theorem's hypothesis, the Riemann hypothesis, is the Lean theorem
`riemannHypothesis`. Since $k\le n/2$, $p\ge n-k+1>k$, so $p$ divides
$n(n-1)\cdots(n-k+1)=k!\binom nk$ but not $k!$, and hence divides
$\binom nk$. Then
$P(\binom nk)\ge p\ge n-k+1\ge\min(n-k+1,k^{1+c})$ for every $c>0$. No step
assumes $n$ large.

## How to verify

Read the [proof](_proof.md): the input, its locator and the discharge of its
hypothesis (Section 1), the arithmetic that a nonempty range needs $n\ge53$
(Section 2), the prime in the numerator block (Section 3), its divisibility
(Section 4) and the inequality of Problem 683 (Section 5). Section 6 proves
the first instance, $(n,k)=(54,27)$, and the consequences that this card and
the claim page state: the range of $n$ for each $k\ge9$, its reach, and the
comparison with the accepted partial claims. The proof involves no
computation of its own: every numerical inequality is checked by hand on the
page. Theorem 5 rests, for $x\le4\cdot10^{18}$, on the prime-gap computation
its paper cites.

## Current standing

Tier 1: a whole-claim review of 2026-11-25 by a fresh-context reviewer charged
to refute it examined the card's statement and Statement section and the
[proof](_proof.md), as they stood at 2026-11-25T13:23:02Z, and reported
**refutation-failed**; a distinct fresh-context grader graded the report PASS
on 2026-11-25 ([grade](evidence/verify/whole_statement/grade.md);
[record](evidence/verify/whole_statement/_index.md)). Reviewer and grader are
each a fresh-context instance of Claude Opus 5.5. The current statement and
proof are the reviewed text. The review found no defect in the statement or
the proof. The reviewer's computations, for $n\le10^7$ and for
$9\le k\le20000$, are cross-checks, not coverage. The claim has no Lean proof.

The proof's one literature premise is Carneiro, Milinovich and
Soundararajan's Theorem 5, a refereed theorem, recorded on its library page
as claims checked; the review read it at claims checked and proof partially
verified: the statement clause by clause at arXiv v2 and the paper's §6 in
full, with the estimates (6.9) and (6.12) to (6.15), the values of $J(F)$ and
$\|F\|_1$, the contour shift of Lemma 7 and the computation behind (1.15) not
verified, and the journal version not compared. Through Theorem 5, every
instance with $n-k+1\le4\cdot10^{18}$, the first instance $(54,27)$ included,
rests on that unverified computation and does not use the Riemann hypothesis.
The paper's Lemma 7 writes $|\mathrm{Re}(\gamma)|$ for
$|\mathrm{Im}(\gamma)|$, a typo on which nothing depends. Theorem 5's
hypothesis, the Riemann hypothesis, is discharged by the Lean theorem linked
above, which the library accepts on public verification records under the
named exception of `docs/anatomy.md` "Tiers"; the review checked its
statement against Mathlib's definition and did not read its proof, so the
claim is unconditional exactly as far as the library accepts that theorem.
The premise page's one-line statement of it, which omits $s\ne1$, is exact,
since Mathlib proves `riemannZeta 1 ≠ 0`. The proof also uses Euclid's lemma
and elementary calculus. Nothing remains open inside the statement; Problem
683 stays open.

**Dependency roles.** None: the claim declares no dependency, and its proof
cites no other native claim.
