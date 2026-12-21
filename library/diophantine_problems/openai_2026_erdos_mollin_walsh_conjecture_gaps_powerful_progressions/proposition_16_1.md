---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/proposition_16_1
title: Proposition 16.1 (Finite ranges)
desc: |
  OpenAI reports that none of 46 powerful pairs one apart and 15 pairs
  two apart in the specified ranges extends to a powerful progression
  on the left.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|December 2026 preprint]],
Proposition 16.1 (p. 174), for $d=1,2$ count positive powerful pairs
$n,n+d$ with $n>d$, writing $b=\prod_{v_p(n)\ {\rm odd}}p$ over primes.
The paper claims exactly the following counts under the stated conditions.

- For $d=1$, with $4\mid n$ and $nb^3\le2^{114}$, there are 46 pairs.
- For $d=2$, with $n$ odd and $nb^3\le3\cdot2^{126}$, there are 15 pairs.

In each pair, some prime divides $n-d$ exactly once.

**Proof.** The reduction on pp. 174–175 writes $n=bh^2$, so that
$d(n+d)$ is the norm of $d+h\sqrt{-db}$. The search enumerates pairs of
ideal lattice vectors, listing one vector directly and solving a
quadratic or cubic equation for the other. Table 16.1 on p. 183 gives
the counts.

**Read status.** Claims checked against p. 174. The opening reduction
and the computational summary on pp. 183–184 were read. The enumeration
and certificates were not checked here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  uses $d=1$ with
  [[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_4|Theorem 15.4]].
