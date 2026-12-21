---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture
title: The triangular lattice comparison fails at radius six
desc: |
  The Lean statement negates the eventual bound of $nf(t)$ on directed
  close pairs in one-separated planar sets, using $t=6$ and $f(6)=126$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Snyder and AItoBit's
[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/_index|Lean development]],
`Challenge.lean` and `Solution.lean`, `Erdos662.not_globalThresholdConjecture`.

**Statement.** Write $f(t)$ for the number of nonzero integer pairs
$(a,b)$ with $a^2+ab+b^2\le t^2$. The theorem claims there exists a real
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

**Read status.** Claims checked on 20 December 2026. Read the definitions,
the target, the concluding reduction and the use of the replicated patches.
The lattice counts and Lean proof were not independently checked.
