---
name: ramsey_theory/zhang_et_al_2026_balanced_edge_colourings_no_rainbow_clique/theorem_1_1
title: "Theorem 1.1. Balanced colorings without a rainbow clique"
desc: |
  For each $q\ge4$ the report specifies a base order all of whose positive
  powers admit a balanced coloring avoiding rainbow $K_q$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** The
[[ramsey_theory/zhang_et_al_2026_balanced_edge_colourings_no_rainbow_clique/_index|Ansatz report]],
Theorem 1.1 (p. 1), takes $q\ge4$, $m=\binom q2$ and

$$
R_q=\begin{cases}
2m+1 & q\in\{4,5,8,9\},\\
m+1 & q\in\{6,7,10,11\},\\
4m+1 & q\ge12.
\end{cases}
$$

For every integer $k\ge1$ the report claims an $m$-coloring of
$K_{R_q^k}$ in which each vertex has degree $(R_q^k-1)/m$ in every
color and no $q$ vertices span all $m$ colors.

**Proof pointer.** The proof on p. 6 combines the explicit small bases
of Sections 4--8 and the random pairing of cyclic distance classes in
Section 3 with Axenovich and Clemen's amplification argument (Lemma 2.1).
Section 9 reports exhaustive checks of the eight small bases.

**Read status.** Claims checked on 2026-12-20 against Theorem 1.1, with
the proof outline and verification description read. The individual bases
and search code were not checked.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. The orders are
  unbounded and congruent to $1$ modulo $m$, excluding each such clique.
