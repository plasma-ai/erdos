---
name: polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_2
title: Theorem 1.2 on the interval of subsequential limits
desc: |
  With a finite absolute exponential moment, the preprint claims the almost
  sure limit set $[1/\pi,1/\pi+C_*]$ for the normalized real root count,
  with $C_*>1/\pi$ determined by a Gaussian zero-count rate function.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/_index|Chen et al.]],
arXiv:2611.16157v2, (1.1), (1.4), (1.5) and Theorem 1.2, pp. 1–3.

## Statement

For one sequence of independent, identically distributed real variables
$\xi_j$ of mean zero and variance one with $\mathbb E e^{\lambda|\xi_0|}$
finite for some $\lambda>0$, let $N_n$ be the number of distinct real roots
of $\sum_{j=0}^n\xi_jx^j$, with count zero for the zero polynomial. Put

$$
\psi(\theta)=\frac1{4\pi}\int_{\mathbb R}
\log\left(1+(e^{2\theta}-1)\operatorname{sech}(\pi t/2)\right)\,dt,
\qquad J(a)=\sup_{\theta\ge0}(a\theta-\psi(\theta)).
$$

Let $C_*>1/\pi$ be the unique solution of $J(C_*)=1$. The authors claim
that almost surely $N_n/\log n$ has lower limit $1/\pi$, upper limit
$1/\pi+C_*$ and the entire closed interval between them as its set of
subsequential limits. The subsequence may depend on the sample and the
target value.

**Proof pointer.** Sections 2–4 compare reversed polynomials to a Gaussian
process with covariance $\operatorname{sech}(u-v)$ by a strong
approximation. The proof on p. 45 combines
[[polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_1|Theorem 1.1]]
with Propositions 4.2 and 4.3 and Lemmas A.1 and A.4. The normalized
exterior count has vanishing consecutive increments in this argument,
so it visits neighborhoods of every point between its two limits. The
interior count translates the interval by $1/\pi$.

**Read status.** Claims checked. The statement, proof outline and concluding
argument were read. The supporting estimates were not verified.

## Bears on

- [[../wiki/problems/polynomials/E0521/_index|Problem 521]] is the sign
  case of this claim, treated in
  [[polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/corollary_1_3|Corollary 1.3]].
