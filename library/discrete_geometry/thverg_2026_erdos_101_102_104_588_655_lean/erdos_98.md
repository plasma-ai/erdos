---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98
title: "Erdos98.erdos_98 on distances in general position"
desc: |
  ThVerg claims that the minimum number of distinct distances among n
  planar points with no three collinear and no four concyclic grows
  faster than n.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** ThVerg (GitHub account),
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|Lean proofs of Erdős problems]],
[`Proofs/Erdos98.lean`](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/00f18792b3c6700af903d51ef5d4102b4d655fd7/Proofs/Erdos98.lean),
15 December 2026, `OMA.solution` at the end of the file. The README
and `LICENSE` give Apache 2.0 (read 20 December 2026). The
[submission](https://github.com/lefttosolve2/open-math-agents/pull/300299)
names Codex and `gpt-6.3-astra`.

**Statement.** For each $n$ take the least cardinality $h(n)$ of

$$
\{\,\|x-y\|:x,y\in P,\ x\ne y\,\}
$$

over all $P\subset\mathbb R^2$ of size $n$ containing neither a collinear
triple nor a concyclic quadruple. The claim is that $h(n)/n\to\infty$.
The type is that of
[`Erdos98.erdos_98`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/98.lean).
There `h` is a natural-number infimum. The set of distances is an image of
the off-diagonal pairs, so repetitions and the order of a pair do not
affect its size.

**Proof pointer.** The submission describes a contradiction between
incidence estimates limiting affine agreement of field automorphisms and
a packing argument forcing two normalized distance charts close enough for
rigidity to give more agreement. In `NY.Lnd.spr` the author combines
`SK.tos`, `SK.KO` and `SF.u5` to exclude sets with at most $Cn$ distances
for each positive integer $C$ and all sufficiently large $n$.
Lemma `G6` (line 194) constructs an admissible set by induction. Thus
`Nat.sInf_mem` supplies a minimizer to which the uniform bound applies.

**Read status.** Claims checked. The formal-conjectures statement and
definitions, `G6`, the closing reduction and `Checks/Erdos98.lean` were
read on 20 December 2026. The incidence and rigidity arguments were not
checked. No Lean build or replay was made here.

**Bears on.** This is the full affirmative answer claimed for
[[../wiki/problems/distance_problems/E0098/_index|Problem 98]].
