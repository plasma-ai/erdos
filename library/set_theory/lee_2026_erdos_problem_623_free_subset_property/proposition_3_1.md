---
name: set_theory/lee_2026_erdos_problem_623_free_subset_property/proposition_3_1
title: "Proposition 3.1: singleton forbidden sets give countable ones"
desc: |
  In ZFC, for every infinite cardinal kappa, FS_1(kappa, omega) is
  equivalent to FS_omega(kappa, omega): free sets for maps with forbidden
  sets of size at most one give free sets for countable forbidden sets.
created: 2026-10-08T15:34:40Z
updated: 2026-12-22T02:57:11Z
---

***

**Source.** Sungchul Lee, Erdős Problem 623 and the Free-Subset Property,
preprint dated June 4, 2026; Proposition 3.1, p. 2, proof pp. 2--3. The
edition read is identified on the [[set_theory/lee_2026_erdos_problem_623_free_subset_property/_index|source card]].

## Statement

**Proposition 3.1** (p. 2). In ZFC, for every infinite cardinal $\kappa$,

$$
\mathsf{FS}_1(\kappa,\omega)\iff\mathsf{FS}_\omega(\kappa,\omega).
$$

$\mathsf{FS}_\mu(\kappa,\lambda)$ is Definition 2.1 (p. 2), recorded on the
[[set_theory/lee_2026_erdos_problem_623_free_subset_property/proposition_2_2|Proposition 2.2 page]]: every map from
$[\kappa]^{<\omega}$ to $[\kappa]^{\le\mu}$ has a free set in
$[\kappa]^\lambda$. The paper names the forward direction
$\mathsf{FS}_1(\kappa,\omega)\Rightarrow\mathsf{FS}_\omega(\kappa,\omega)$
the essential point of its argument (p. 1).

## Proof pointer

The backward direction is immediate from the definition (p. 2). For the
forward direction (pp. 2--3), choose a sequence $e_i(A)$, $i<\omega$,
whose range contains $F(A)$, allowing extra values for finite or empty
sets. Fix an injection
$N\colon\omega\times\omega\to\omega$ with $N(i,k)>k$ (the paper's example
is $N(i,k)=2^i(2k+1)$). A map $G$ sends a finite set $B$
of size $n=N(i,k)$ to $\{e_i(A_B)\}$, where $A_B$ is the set of the
$k$ least elements of $B$, and sends $B$ to $\varnothing$ when $|B|$
is not in the range of $N$. The first $\omega$ elements of a $G$-free set
$Y\in[\kappa]^\omega$ form an $F$-free set $Z$. Indeed, if a finite
$A\subseteq Z$ has $y=e_i(A)\in F(A)\cap(Z\setminus A)$, enlarge $A$
to a subset $B$ of $Y\setminus\{y\}$ of size $N(i,|A|)$. For nonempty
$A$ take all new points above $\max A$, possible since $Z$ has order
type $\omega$. For $A=\varnothing$ take any $N(i,0)$ points other than
$y$. Then $G(B)=\{y\}$ contradicts the freedom of $Y$.

**Read depth.** Proof verified for Proposition 3.1. The
[[../wiki/problems/set_theory/E0623/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
checks the coding on pp. 2–3, including the choice of $Z$ when $Y$ has
a last element.

## Dependencies

None beyond Definition 2.1.

## Bears on

- [[../wiki/problems/set_theory/E0623/_index|Problem 623]]: with
  $\kappa=\aleph_\omega$ the proposition is the second link of
  [[set_theory/lee_2026_erdos_problem_623_free_subset_property/corollary_5_1|Corollary 5.1]], passing from the problem's single-valued
  maps to maps with countable forbidden sets.
