---
name: set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1
title: Theorem 1.1 on Latin rectangles
desc: |
  Mineev and Devin give a factorial and exponential approximation with
  relative error tending uniformly to zero for $0\le k<n$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:47:05Z
---

***

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/_index|Mineev and Devin]],
December 2026, Theorem 1.1 (p. 2). Let $L(k,n)$ count $k\times n$ arrays
over $n$ symbols with no repetition in any row or column. Put

$$
\Phi(k,n)=(n!)^k\left(\frac{n!}{(n-k)!}\right)^{2n}
\frac{((n-k)n)!}{(n^2)!}\exp\left(-\frac{k}{2}+\frac{k}{3n}\right).
$$

**Statement.** As $n\to\infty$,
$\sup_{0\le k<n}|L(k,n)/\Phi(k,n)-1|\to0$. The Lean
theorem `Erdos725Target.erdos_725` in `Solution.lean` states that for
every function $k:\mathbb N\to\mathbb N$ with $k(n)\le n$ for all $n$,

$$
L(k(n),n)\sim\Phi(\min(k(n),n-1),n).
$$

This uses `answer` in `Erdos725Target.lean`, including the
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|square case]].
For each $n\ge1$ choose a $k(n)<n$ maximizing the relative error and
set $k(0)=0$. Applying the Lean theorem to this function gives the
uniform limit.

**Proof pointer.** The outline on p. 3 uses switchings and spectral
estimates when $n/2\le k\le n-n^{0.55}$. To count near-squares, the
authors split a square into two rectangles on complementary regular
bipartite graphs. They argue that the number of ordered decompositions
of the denser graph into matchings varies by a factor $1+o(1)$, so the
count of possible missing graphs relates the two ranges. See Sections 6–11.

**Read status.** Claims checked on p. 2 and in the Lean definitions and
theorem. Only the outline and selected proof steps were read. The
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/replay_receipt|kernel replay]]
and
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the uniform asymptotic for the labeled count.

## Bears on

- [[../wiki/problems/set_systems/E0725/_index|Problem 725]].
  This includes heights arbitrarily close to the number of columns.
