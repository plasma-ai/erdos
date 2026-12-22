---
name: covering_systems/snyder_2026_erdos_problem_1188/erdos1188_loglog_ratio_tendsto_one
title: Research.erdos1188_loglog_ratio_tendsto_one
desc: |
  The number of minimal distinct covering systems with moduli at most
  $x$ satisfies $F(x)=\exp(x^{1+o(1)})$.
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T05:39:21Z
---

***

**Source.** [[covering_systems/snyder_2026_erdos_problem_1188/_index|Star Fleet Math]],
entry F-023 of 12 July 2026. In `Proof/Research/`, see `coveringCount`
in `Basic.lean` and `erdos1188_loglog_ratio_tendsto_one` in
`SparseAsymptotic.lean`, both in the `Research` namespace.

**Statement.** For a natural number $x$, count unordered families
of residue classes with distinct moduli in $[2,x]$ that cover every
integer and cease to do so on deleting any class. Use the least
nonnegative representative of each class. The count $F(x)$ satisfies

$$
\lim_{x\to\infty}\frac{\log\log F(x)}{\log x}=1.
$$

Write $b(x)=1+\lfloor\log_2(x+1)\rfloor$. The bundle uses the upper
bound $(x+2)^{x+1}$ for every natural $x$ and, for a fixed positive
integer $D$ and all sufficiently large natural $x$, the lower bound
$2^{\lfloor x/(2048D b(x)^4)\rfloor}$. The floor comes from natural
number division in `explicit_sparse_coarse_lower` in
`SparseCoarseBound.lean`. The upper bound is
`coveringCount_le_elementary` in `UpperBound.lean`.

**Proof sketch.** Each modulus is absent or has a single residue,
giving the upper bound. For the lower bound, use the first $m$ primes
and a closing prime. At a later base prime each nonzero residue gets a
pair of earlier primes where the required residues are zero. The first
nonzero base residue of an integer therefore supplies a covering class.
The closing prime supplies a class when all base residues vanish.
Reserving a closing class with just one base prime for each index
gives an integer covered only by any prescribed base class.

In Plasma AI's [written reconstruction](../../../wiki/problems/covering_systems/E1188/claims/evidence/assets/whole_claim/derivation.md),
each late residue has two choices of pair, disjoint from the choices
for other residues at that prime. Factorization recovers every choice
from the set of moduli. There are at least $m^2/4$ independent choices
between two pairs and no modulus exceeds $30000m^2(\log m)^4$ for
large $m$. Taking $m=\lfloor\sqrt{x/30000}/(\log x)^2\rfloor$ gives
the lower bound with a real exponent $x/(2048D b(x)^4)$ and $D=30000$
for every sufficiently large real $x$. This constant belongs to the
written proof. The formal argument chooses its own coefficient.

**Read status.** Claims checked against the bundle's definition and
statements. The [[../wiki/problems/covering_systems/E1188/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/covering_systems/E1188/claims/evidence/verify/whole_claim/grade|grade]] cover the written
reconstruction only. No build, kernel replay or formal audit was made.

**Bears on.** The [[../wiki/problems/covering_systems/E1188/claims/2026_07_12_snyder|estimate submitted by Snyder]]
answers [[../wiki/problems/covering_systems/E1188/_index|Problem 1188]] at the scale of
$\log\log F(x)$. These bounds do not fix the order of $\log F(x)$.
