---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1
title: Theorem 1
desc: |
  For every $\varepsilon>0$ there are arbitrarily large finite sets $A$
  of positive integers with $\sum_{a\in A}\cos(2\pi at)$ above
  $-\varepsilon\sqrt{|A|}$ throughout the circle.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

***

**Statement.** The
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/_index|manuscript]],
p. 1, writes $f_A(t)=\sum_{a\in A}\cos(2\pi at)$ on $\mathbb R/\mathbb Z$.
Theorem 1 gives, for every $\varepsilon>0$, arbitrarily large finite
sets $A$ of positive integers such that $f_A(t)>-\varepsilon\sqrt{|A|}$
for every $t$.

**Quantitative form.** For each sufficiently large $T$ the manuscript
claims in (1) that arbitrarily large prime squares $P=p^2$ admit sets
of integers $A\subset[1,\lceil PT^2\rceil]$ with

$$
|A|\asymp P/T,\qquad
\min_t f_A(t)\ge -C\frac{\log T}{\sqrt T}\sqrt{|A|},
$$

with absolute constants. This would imply Theorem 1 by taking $T$ large
enough that the coefficient is below $\varepsilon$, then $p$ large
enough that $|A|$ exceeds any prescribed threshold.

**Proof pointer.** Section 6 combines the weighted estimates (9) and (10)
with the discrepancy rounding of Lemma 4. The error at zero controls the
number of frequencies retained. In `ChowlaOpus/Main.lean`, `main_theorem`
combines `weights_final` and `rounding_final`. The declaration
`cosine_counterexample` in `Solution.lean` states the qualitative conclusion
for real $t$, without the estimate (1).

**Read status.** Claims checked against p. 1, §6 and the Lean statements
at the revision on the card. The
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/replay_receipt|kernel replay]]
and
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the qualitative theorem. Neither target
specifies a prime square, a support interval, the size estimates or the
rate in (1). The written proof of those estimates is unchecked here.

**Bears on.** Theorem 1 disproves
[[../wiki/problems/analysis/E0510/_index|Problem 510]] even for positive
integers and arbitrarily large sizes.
