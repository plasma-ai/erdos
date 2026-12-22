---
name: divisors/guillabert_2026_crx_erdos_886/erdos_886
title: Erdos886.erdos_886
desc: |
  Guillabert proves in Lean that for each $\epsilon>0$ all large
  $n$ have boundedly many divisors in the upper window of length
  $n^{1/2-\epsilon}$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** [[divisors/guillabert_2026_crx_erdos_886/_index|Guillabert]],
`Solution.lean`, `Erdos886.erdos_886` and `Erdos886Divisors`.

**Statement.** For every real $\epsilon>0$ the theorem asserts the
existence of a natural number $K$ such that, for all sufficiently large
positive integers $n$, at most $K$ positive divisors $d$ of $n$ satisfy
$\sqrt n<d<\sqrt n+n^{1/2-\epsilon}$.

**Proof pointer.** `Erdos886Route.main` in `Derivations.lean` takes a
joint radical bound as a hypothesis. `Solution.lean` supplies OpenAI's
theorem `jointRadicalBound`. For the least divisor $d_0$ in the interval
and any larger divisor $d_i$ there, write $d_i/d_0=a_i/b_i$ in lowest
terms. Both $a_i$ and $b_i$ divide $n$, and

$$
\frac{a_i}{a_i-b_i}=\frac{d_i}{d_i-d_0}>n^\epsilon.
$$

Take $k=\lceil4/\epsilon\rceil+1$ such ratios, allowing repetitions,
and put $\eta=\min(\epsilon/2,1/2)$. Off the zero set of a fixed
nonzero polynomial $P$, the joint radical bound and `mean_jointRad_le`
give

$$
(1-\eta)\sum_i\log a_i\le\log n+\sum_i\log(a_i-b_i)+O_\epsilon(1).
$$

Since $a_i\le n$, the ratio estimate then gives
$(k(\epsilon-\eta)-1)\log n\le O_\epsilon(1)$. The coefficient is
at least one, giving the contradiction in `core` for all large $n$.
Thus $P$ vanishes on every $k$-tuple of ratios. If there were more
than $\deg P$ distinct ratios, interpolation in each variable would
force $P=0$. Counting $d_0$ gives $K=\deg P+1$.

**Read status.** Proof verified for `Erdos886.erdos_886`. The
[[divisors/guillabert_2026_crx_erdos_886/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the full proof and its dependencies. The
[[divisors/guillabert_2026_crx_erdos_886/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms that both endpoints are strict, the multiplier
is one and the same $K$ works for all large $n$ at fixed $\epsilon$.

**Bears on.** This is the affirmative statement of
[[../wiki/problems/divisors/E0886/_index|Problem 886]].
