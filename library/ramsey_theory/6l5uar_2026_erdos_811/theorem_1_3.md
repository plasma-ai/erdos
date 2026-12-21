---
name: ramsey_theory/6l5uar_2026_erdos_811/theorem_1_3
title: "Theorem 1.3. Thresholds by 2-core"
desc: |
  The preprint gives positive families by specifying the core left after
  repeatedly deleting vertices of degree at most one.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/6l5uar_2026_erdos_811/_index|Version 1.0.0]],
Theorem 1.3 and Table 1 (p. 4), take $G$ without isolated vertices,
with $m\ge1$ edges and $v$ vertices. In the following cases the paper
claims a rainbow $G$ in every balanced $m$-coloring of $K_{mt+1}$ if
$t\ge\max(v-1,t_0)$. It gives the following sufficient values of $t_0$.

- Empty core, $K_3$ or $K_4$ minus an edge, and $C_4$ for $m\ge5$
  have $t_0=1$. For $C_4$ at $m=4$ take $t_0=4$.
- For $C_5$ take $36,32,2,1$ for $m=5$, $6$, $7$ and $m\ge8$, respectively.
- For the house (a triangle and square sharing an edge) take $366,2,2,1$
  for $m=6$, $7$, $8$ and $m\ge9$, respectively.
- For $K_{2,3}$ with $m\ge7$ and the bowtie with $m\ge8$ take $1$.
- For $2K_3$ take $28,9,7$ for $m=8,9,10$, respectively, then $6$ for
  $11\le m\le14$ and $5$ for $m\ge15$. At $m=10$ the first admissible
  $t\ge7$ is $8$.

**Proof pointer.** Sections 2--5 use counting arguments, finite certificates
and [[ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2|greedy extension]].
For $C_5$ at $m=5$ the paper distinguishes the certificate threshold $36$
from the Lean threshold $375$.

**Read status.** Claims checked on 2026-12-20 against the theorem and
table, with selected proof steps and Lean declarations. The proofs and
certificates were not verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Gives whole
  families, with the edge restrictions essential for the last two rows.
