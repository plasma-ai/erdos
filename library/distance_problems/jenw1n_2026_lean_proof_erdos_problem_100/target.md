---
name: distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/target
title: "Bounty.target for the diameter problem"
desc: |
  JenW1N claims a constant C > 0 such that for all large n every admissible
  n-point set in the plane has diameter greater than Cn.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/_index|JenW1N]],
[Conjectures.io result](https://conjectures.io/results/17d91a27-7493-4ca3-841b-c1763651f34a),
certified 16 December 2026, *Formal statement* and *Theorems established*,
`Bounty.target`. The
[Lean preview](https://conjectures.io/results/17d91a27-7493-4ca3-841b-c1763651f34a/solution)
identifies `Diameter100.Target` with the type of `Erdos100.erdos_100`.

**Statement.** There exist $C>0$ and $N$ such that for every integer
$n\ge N$ and every $A\subset\mathbb R^2$ with $|A|=n$, if any two
different values in

$$
\{\,\|p-q\|:p,q\in A\,\}
$$

differ by at least one, then $\operatorname{diam} A>Cn$. The record
prefixes the proposition with `True ↔`. In
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/100.lean),
`DistancesSeparated` compares all pairs, including $p=q$. Comparison
with zero forces every positive distance to be at least one.

**Proof pointer.** In `Main.lean`, lines 18–84, take a subset maximizing
$M=|A|/\max(1,\operatorname{diam} A)$. Separation passes to subsets.
A uniform upper bound $K>0$ on $M$ for such maximizing sets suffices,
with $C=1/(2K)$. Lines 421–441 reduce this to `ThresholdEstimates`.
For some $B\ge1$, $k\in\mathbb N$ and $M_0$, each maximizing set with
$M\ge M_0$ must admit $t\ge1$ and $0\le\rho\le1$ with

$$
M^2\le Bt\rho^{20},\qquad t\rho^5\le BM\log^k(100+M+t).
$$

The site's review describes bounds on points of a maximizing set on a
conic and incidence estimates in the style of Guth and Katz.

**Read status.** Claims checked on 20 December 2026. The displayed target,
separation condition and reductions above were read. Only the first 500
of 53,728 lines were available in the preview. The proof of the estimates
and the final declaration were not read, built or replayed here.

**Bears on.** The two separation conditions of
[[../wiki/problems/distance_problems/E0100/_index|Problem 100]] are
exactly the one condition above. The reported theorem takes no additional
hypotheses.
