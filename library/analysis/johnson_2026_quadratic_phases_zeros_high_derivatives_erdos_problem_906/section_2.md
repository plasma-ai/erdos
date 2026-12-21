---
name: analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/section_2
title: "Section 2: a family of quadratic-phase series"
desc: |
  States a sufficient condition on the coefficients of an entire series
  with irrational quadratic phase for every fixed disk to contain zeros
  of all sufficiently high derivatives.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

Let $\alpha$ be real and irrational. Take positive $b_j$ with $b_1=1$,
$b_j\to\infty$ and $1\le b_{j+1}/b_j\le\sqrt{(j+1)/j}$ for every $j\ge1$.
Put $c_0=1$ and $c_k=\prod_{j=1}^k b_j$. Johnson claims that

$$
f(z)=\sum_{k\ge0}\exp(\pi i\alpha k^2)c_k\frac{z^k}{k!}
$$

is transcendental entire and that every open disk contains a zero of
$f^{(n)}$ for all sufficiently large $n$. Example (1) takes $\alpha=\sqrt2$
and $b_j=\sqrt j$, giving $|f(z)|\le\sqrt2\exp(|z|^2)$.

**Source.**
[[analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/_index|Johnson]],
Zenodo 25123477, Sections 1–2, pp. 1–3, equations (1) and (2).

**Read status.** Claims checked against pp. 1 and 3. Selected proof steps
were read without verifying the proof.

## Proof pointer

Section 2 bounds $\log|f^{(n)}(z)/f^{(n)}(0)|/b_n$ above and uses angular
cancellation to approach the bound on each fixed circular arc. On a disk
without zeros along a subsequence, harmonic compactness would give a
harmonic limit equal to $|z|$ away from zero.

**Bears on.** [[../wiki/problems/analysis/E0906/_index|Problem 906]].
The claimed property implies density along every subsequence of orders.
