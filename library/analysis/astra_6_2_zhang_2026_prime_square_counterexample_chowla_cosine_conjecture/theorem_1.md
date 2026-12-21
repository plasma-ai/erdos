---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1
title: Theorem 1
desc: |
  Claims that for every $\varepsilon>0$ there are arbitrarily large finite
  sets $A$ of positive integers with $\sum_{a\in A}\cos(2\pi at)$ above
  $-\varepsilon\sqrt{|A|}$ throughout the circle.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** The
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/_index|manuscript]],
p. 1, Theorem 1 and (1), writes $f_A(t)=\sum_{a\in A}\cos(2\pi at)$ on
$\mathbb R/\mathbb Z$. For each sufficiently large $T$ it claims that
arbitrarily large prime squares $P=p^2$ admit sets of integers
$A\subset[1,\lceil PT^2\rceil]$ with

$$
|A|\asymp P/T,\qquad
\min_t f_A(t)\ge -C\frac{\log T}{\sqrt T}\sqrt{|A|},
$$

with absolute constants. For any $\varepsilon>0$ and $N\in\mathbb N$, take
$T$ large enough that the coefficient is below $\varepsilon$, then $p$
large enough that $|A|\ge N$. This gives the strict lower bound
$f_A(t)>-\varepsilon\sqrt{|A|}$ for every $t$, the counterexample in
[[../wiki/problems/analysis/E0510/_index|Problem 510]].

**Proof pointer.** Section 6 combines the weighted estimates (9) and (10)
with the discrepancy rounding of Lemma 4. The error at zero controls the
number of frequencies retained. In `ChowlaOpus/Main.lean`, `main_theorem`
combines `weights_final` and `rounding_final`. The declaration
`cosine_counterexample` in `Solution.lean` states the qualitative conclusion
for real $t$, without the estimate (1).

**Read status.** Claims checked against p. 1, §6 and the Lean statements at
the revision on the card. No proof check or Lean build here.
