---
name: set_systems/thiim_2026_leanified_proof_erdos_problem_776/is_erdos_threshold_of_ge_378
title: "Erdos776.Uniform.isErdosThreshold_of_ge_378 and the existence criterion"
desc: |
  The least strict cutoff is $2r+5$ for $r\ge378$. For $r\ge4$ and
  $n\ge r+1$, maximum equality is equivalent to attaining $n-3$ sizes.
created: 2026-12-22T04:51:51Z
updated: 2026-12-22T04:51:51Z
---

***

**Source.** [[set_systems/thiim_2026_leanified_proof_erdos_problem_776/_index|M. Thiim]],
17 July 2026, namespace `Erdos776.Uniform`.
The two declarations are
[`isErdosThreshold_of_ge_378`](https://github.com/mthiim/erdos_776/blob/1ca43203123642edaac45bf00b6fc333c848b4c9/Erdos776/Uniform/LowerWindow/PhaseAssembly.lean#L236-L239)
and
[`extremalOccupiedLevels_eq_middle_iff`](https://github.com/mthiim/erdos_776/blob/1ca43203123642edaac45bf00b6fc333c848b4c9/Erdos776/Uniform/GlobalThreshold.lean#L47-L75).

## Statement

Let $g(n,r)$ be the maximum number of distinct sizes in an antichain
on $n$ elements having at least $r$ members of each size present.
For every integer $r\ge378$, the least nonnegative integer $N$ such
that $g(n,r)=n-3$ for every integer $n>N$ is $2r+5$.

For integers $r\ge4$ and $n\ge r+1$, equality $g(n,r)=n-3$ is
equivalent to the existence of such an antichain with exactly $n-3$
distinct sizes.

## Proof

The last step in `PhaseAssembly.lean` chooses the maximal anchor
index and uses the phase bounds to prove `LowerWindowFits r`.
The theorem `isErdosThreshold_of_lowerWindowFits` turns this capacity
bound into the threshold assertion.

The equivalence comes from `GlobalThreshold.lean`. Every admissible
family has at most $n-3$ sizes in the given range. Since $n-3>0$,
a finite maximum equal to $n-3$ must be attained by an admissible
family. Conversely, such a family attains the upper bound.

**Read status.** Proof verified for both declarations. The
[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/replay_receipt|kernel replay]]
and
[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the two statements above. The review found
a full asymptotic answer to
[[../wiki/problems/set_systems/E0776/_index|Problem 776]]
and partial coverage of the exact threshold claim. Neither check
covers the finite certificates for $4\le r\le377$.
