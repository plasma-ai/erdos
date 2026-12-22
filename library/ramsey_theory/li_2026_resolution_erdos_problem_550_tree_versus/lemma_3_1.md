---
name: ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/lemma_3_1
title: "Lemma 3.1. The unrestricted regular-matching embedding fails"
desc: |
  The conditional degree tests in Li v1 leave the number of cuts
  uncontrolled relative to cluster size, even for a star.
created: 2026-12-22T05:21:47Z
updated: 2026-12-22T05:21:47Z
---

***

## Statement under examination

In [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/_index|Li v1]], pp. 3–4,
Lemma 3.1 uses $0<\varepsilon,\xi,d\le1$ and parameters satisfying
$\tau/s\le\varepsilon\le\xi^2d/400$. In a graph $G$ of order $M$
with an $\varepsilon$-regular partition of cluster size $s$, let
$G_d$ keep just the edges in regular cluster pairs of density at
least $d$. Let $XY$ be an edge of the reduced graph and
$\mathcal M$ a matching there avoiding $X,Y$.

Give a tree $S$ a $\tau$-fine partition
$(W_X,W_Y,\mathcal D_X,\mathcal D_Y)$ as in Hladký and Piguet,
Definition 5.2. The $W$ sets are cuts, and the $\mathcal D$ families
consist of the remaining small subtrees. Take disjoint sets $V^X,V^Y$
in the union of the matched clusters. For each $A\in\{X,Y\}$ and each
matched pair $CD$ require

$$
|C\cap V^A|=|D\cap V^A|\in\{0\}\cup(\varepsilon s,s].
$$

Whenever $\mathcal D_A$ is nonempty require

$$
e_{G_d}(A,V^A)/s\ge v(\mathcal D_A)+\xi M,
$$

where $v$ counts the vertices in the family. The claimed conclusion
is $S\subseteq G$.

**Read depth.** Claims checked and **refuted-as-stated**. The
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/report|first review]]
and [[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/grade|grade]]
give a path counterexample with both degree tests active. The
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/report|combined review]]
and [[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/grade|grade]]
give the following simpler example.

## Counterexample

Take $s=2000$ clusters each of size $s$ with just one complete pair
$XY$, no other edges and no exceptional vertices. Set
$\tau=d=\xi=1$ and $\varepsilon=1/1000$. Every distinct pair is
regular and $1/2000\le1/1000\le1/400$. Use the empty matching and
empty $V^X,V^Y$.

Root a star with $s+1$ leaves at its center. Put the center in $W_X$
and every leaf in $W_Y$. This satisfies the root and parity rules.
The larger cut class has size $s+1\le12(|S|-1)/\tau$. Both subtree
families are empty, so their conditions and the two degree tests
impose no further requirement. Yet the maximum degree in $G$ is
$s$, too small for the center.

## Dependencies and scope

Li specializes [Hladký and Piguet v5](https://arxiv.org/abs/0805.4834v5),
Definition 5.2 on pp. 12–13 and Lemma 5.13 on pp. 19–20. With full
head clusters, empty auxiliary sets and the empty matching, the same
example refutes the displayed implication there read in isolation.
This finding concerns the preprint. The journal text was not assessed.

## Bears on

- [[../wiki/problems/ramsey_theory/E0550/_index|Problem 550]].
  The false implication is invoked on p. 8. In the application
  $s=\Theta(n)$ and $\tau=\lfloor\sqrt s\rfloor$. The proof of
  [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2|Theorem 3.2]]
  uses a separate construction with $o(s)$ cuts that avoids this
  obstruction.
