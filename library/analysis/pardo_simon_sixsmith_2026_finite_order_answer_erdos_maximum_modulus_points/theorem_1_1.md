---
name: analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_1_1
title: "Theorem 1.1 on the number of exact maximum modulus points"
desc: |
  The construction gives one nonmonomial entire function with at least $2n+1$
  maximizers on each of a sequence of circles escaping to infinity.
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:37:16Z
---

***

**Source.** Pardo-Simón and Sixsmith,
[[analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/_index|arXiv:2607.09462v1]],
(1.1) on p. 1 and Theorem 1.1 on p. 2. See §4, especially
Corollary 4.6 on p. 25 and the conclusion on p. 26.

**Statement.** Let $M(r,f)=\max_{|z|=r}|f(z)|$ and let $\nu_f(r)$
count the distinct points where the maximum occurs. The theorem
states that there is a transcendental entire $f$ with bounded
finite singular values, of finite order
$\limsup_{r\to\infty}\log\log M(r,f)/\log r$, such that

$$
\limsup_{r\to\infty}\nu_f(r)=\infty.
$$

The checked conclusion is the existence of a nonzero nonmonomial
entire function satisfying this display.

**Proof of the checked conclusion.** In the logarithmic domain of
§4, the line at $x_n=R_n+1/4$ meets a central passage and $n$
pairs of chambers. The
[[analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_2_2|restricted Cauchy approximation]]
is real-symmetric and varies continuously with the openings.
For each chamber the maximum of $|f(e^z)|$ exceeds the passage
maximum with its gate fully open and is smaller with a sufficiently
narrow gate. The estimates hold independently of all other gates.
Short intervals near the wall endpoints can be discarded uniformly.

On the retained closed intervals the differences of maxima are
continuous. For finitely many chambers the opposite signs on pairs
of faces give simultaneous zeros by Poincaré–Miranda. Taking a
diagonal limit in the product of closed gate intervals gives one
choice satisfying all equations. Symmetry supplies the reflected
equalities. The discarded ends and points outside the translates
give strictly smaller values. The strip has width $\pi$, so
exponentiation preserves the $2n+1$ distinct chosen maximizers.
Thus $\nu_f(e^{x_n})\ge2n+1$ with $x_n\to\infty$. A smaller value
elsewhere on the same circle rules out every monomial.

**Bears on.** This gives an affirmative answer to the first question
of [[../wiki/problems/analysis/E1117/_index|Problem 1117]].

**Read status.** Proof partially verified. The
[[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|grade]]
verify the stated specialization with the additional argument
for the §4 domains. Finite order and membership in $\mathcal B$
are outside the acceptance. Proposition 4.2 was used only to
bound the maps on fixed left portions.
