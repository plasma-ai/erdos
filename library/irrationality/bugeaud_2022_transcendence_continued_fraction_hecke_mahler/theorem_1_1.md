---
name: irrationality/bugeaud_2022_transcendence_continued_fraction_hecke_mahler/theorem_1_1
title: "Theorem 1.1: transcendence of a Hecke–Mahler value"
desc: |
  For an irrational slope in the unit interval the theorem gives
  transcendence at nonzero algebraic arguments in the stated range.
created: 2026-12-22T06:27:14Z
updated: 2026-12-22T06:27:14Z
---

***

**Source.** [[irrationality/bugeaud_2022_transcendence_continued_fraction_hecke_mahler/_index|Yann Bugeaud and Michel Laurent]],
[arXiv:2203.12901v1](https://arxiv.org/pdf/2203.12901v1), 24 March 2022.
The definition is on p. 2 and Theorem 1.1 on p. 3. The proof separates
unbounded and bounded partial quotients in §§5 and 7.

**Theorem 1.1, Hecke–Mahler clause.** Let $\theta$ be irrational with
$0<\theta<1$ and let $0\le\rho<1$ be real. Take nonzero complex
algebraic numbers $b,a$ with $b\ne1$, $|ba^\theta|<1$ and $|b|<1$.
Then the number

$$
F_{\theta,\rho}(b,a)=
\sum_{i\ge1}b^i\sum_{j=1}^{\lfloor i\theta+\rho\rfloor}a^j
$$

is transcendental. The paper denotes $(b,a)$ by $(\beta,\alpha)$.

**Read status.** Claims checked. The
[[../wiki/problems/irrationality/E0269/claims/evidence/verify/two_primes/_index|review of the two-prime case of Problem 269]]
checked the definition, the hypotheses and this conclusion in the
print. It did not verify the proof. The application takes
$\theta=\log p/\log q$, $\rho=0$ and $(b,a)=(1/p,1/q)$ for primes
$p<q$. The slope is irrational by unique factorization and
$ba^\theta=p^{-2}$. The reciprocal slope in
[[../wiki/problems/irrationality/E0269/claims/2026_06_26_fan|Fan's post]]
exceeds one and needs a separate reflection argument.
