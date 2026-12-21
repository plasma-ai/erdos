---
name: analysis/plby_2026_lean_proofs
title: "Boris Alexeev: Lean proofs"
desc: |
  Boris Alexeev's collection of Lean formalizations includes Lecomte's
  estimates for Abelian covers and Cambie and Freschi's sharp coefficient
  for odd cycles in a Ramsey bound.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

# Boris Alexeev: Lean proofs

[[analysis/_index|..]]

[[analysis/plby_2026_lean_proofs/erdos_117|erdos_117]]: Alexeev's Lean development states the logarithmic estimate and root
limit from Lecomte's August paper, for arbitrary groups.

[[analysis/plby_2026_lean_proofs/erdos_569|erdos_569]]: States that the least real coefficient of $e(H)$ in the uniform upper
bound for $R(C_{2k+1},H)$ is $2k+1$ for every $k\ge1$.

[[analysis/plby_2026_lean_proofs/erdos_569_cycle_bound|erdos_569_cycle_bound]]: States $R(C_\ell,H)\le(\ell-1)e(H)+1$ for all $\ell\ge3$ and all
finite simple graphs $H$ without isolated vertices.

***

Boris Alexeev's
[*lean-proofs*](https://github.com/plby/lean-proofs)
collects Lean proofs from several sources. The README identifies
`src/latest/` as the main Lean project. The version read is
[`8822f7dd`](https://github.com/plby/lean-proofs/tree/8822f7ddef30fadbd92e1c6ab4ed897af356af5e)
of 15 September 2026. The source and challenge files for
[[../wiki/problems/ramsey_theory/E0569/_index|Problem 569]] are unchanged
from
[Alexeev's commit](https://github.com/plby/lean-proofs/commit/db51b48dc94e7ecfc53a87e0089b216e02340d06)
dated 26 August 2026 UTC. The commit date alone does not establish the day
of public posting.

**Abelian covers.** The
[[analysis/plby_2026_lean_proofs/erdos_117|Lean statement for Problem 117]]
gives the asymptotic size of a cover by Abelian subgroups in terms of
the largest size of a pairwise noncommuting set. The file credits
Lecomte's sixth Zenodo version.

**The cycle bound.** In `src/latest/ErdosProblems/`,
[`Erdos569.lean`](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos569.lean)
names Stijn Cambie and Andrea Freschi's paper as the source. Its header
specifies Lean and Mathlib 4.33.0 and names no formalizer. The theorem
`cycle_bound` states the bound of
[[ramsey_theory/cambie_2026_general_bound_r_c_k_h/theorem_3|Theorem 3]]
for cycles of every length $k\ge3$ against graphs without isolated vertices.
The file treats triangles and quadrilaterals separately. For $k\ge5$,
`Erdos569/Cycles.lean` uses induction on the number of edges of the other
graph. The one-edge graph gives sharpness in `Erdos569/Sharpness.lean`.
For Problem 569, `erdos_569` states that the least real coefficient in the
linear bound for $C_{2r+1}$ is $2r+1$ for every $r\ge1$.

**License.** The header of `Erdos569.lean`, read on 2026-12-20, says
“Released under Apache 2.0 license as described in the file LICENSE.”
The term recorded here is for that file. Neither `Erdos117.lean` nor
`Erdos117/Basic.lean` gives a license. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 against `Erdos569.lean` and
the definitions and theorem statements in
`src/latest/ComparatorChallenges/ErdosProblems/Erdos569.lean`. The README,
the top-level proofs, the start of the induction in `Cycles.lean` and the
one-edge argument in `Sharpness.lean` were read. The proofs were not
verified. The result page for Problem 117 gives the scope of the reading
of that file. Nothing was built or replayed here.
