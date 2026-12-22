---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture
title: The triangular lattice bound fails for average degree
desc: |
  At some fixed radius $t\ge1$, arbitrarily large one-separated planar
  sets of $n$ points have more than $nf(t)$ directed pairs at distance
  at most $t$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:30:42Z
---

***

**Source.** Snyder and AItoBit's
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/_index|Lean development]],
`Challenge.lean` and `Solution.lean`, `Erdos662.not_globalThresholdConjecture`.

**Statement.** Write $f(t)$ for the number of nonzero integer pairs
$(a,b)$ with $a^2+ab+b^2\le t^2$. The theorem states there exists a real
$t\ge1$ such that for every $N$ some $n\ge N$ points at mutual distances
at least one in the Euclidean plane determine more than $nf(t)$ ordered
pairs of distinct points at distance at most $t$. Thus the average number
of such neighbors exceeds $f(t)$ in
[[../wiki/problems/distance_problems/E0662/_index|Problem 662]].

**Proof pointer.** In `Solution.lean`, `triangularNeighborCount_six` gives
$f(6)=126$. The proof specializes the proposed bound to $t=6$, then invokes
`Research.not_eventualShellSixDirectedAverageBound` in
`Research/GlobalShellSix.lean`. For a proposed cutoff $N$, it takes $N+1$
separated copies of a $365$ by $365$ patch of Snyder's oblique lattice.

**Read status.** Proof verified for the registered theorem. The definitions,
the target, the reduction at radius six and the use of the replicated
patches were read. On 22 December 2026 Plasma AI rebuilt the port offline
with Lean `v4.35.0-rc2`. Comparator accepted the solution, and the
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/replay_receipt|kernel replay]]
checked its full dependency closure. The
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/statement_fidelity/grade|graded statement review]]
covers the existence of a radius. There is no separate statement review
of the witness at $t=6$.

**Bears on.** The main bound in
[[../wiki/problems/distance_problems/E0662/_index|Problem 662]] fails
for the unordered total and the maximum degree too. Each is at least
the average degree. The theorem gives no radius below $\sqrt3$ for the
last question.
