---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1
title: "Theorem 1.1 on the modular boundary and the three alternatives"
desc: |
  States a criterion using the modular supports, parallel circle intervals,
  periodic sets and density tests on exceptional sums.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/_index|Hexagon 2611.00773v1 and the accompanying Lean proof]],
Theorem 1.1 and Sections 2–3, pp. 1–2. The Lean target is
`Erdos335.Proposed.full_periodic_classification` in
`Erdos335/FullPeriodicClassification.lean`.

**Statement.** For sets $A,B$ of positive integers of positive natural
densities let $s=d(A)+d(B)$. Write $R_q(X)$ for all residues $X$ meets
modulo $q$ and put

$$
\gamma=\inf_{q\ge1}|R_q(A)+R_q(B)|/q.
$$

Write $X\sim Y$ for symmetric difference of density zero. The authors
state that $A+B$ has natural density $s$ if and only if $\gamma=s$, or
$s<\gamma$ and at least one of the alternatives below holds.

For alternatives 1 and 3 take some $h\ge1$, $S=R_h(A)$, $T=R_h(B)$ and
$i\in S$, $j\in T$ such that $|S+T|=|S|+|T|-1$ and $i+j$ has just one
representation in $S+T$. Sections are sets of indices $k\ge0$ with
$hk+r\in X$, where $0\le r<h$. Every occupied section other than $A$'s
$i$-section and $B$'s $j$-section has density one.

1. Each distinguished section lies inside, and is equivalent under $\sim$
   to, the preimage of a closed arc under $k\mapsto k\theta\bmod1$ for the
   same irrational $\theta$. Both lengths are positive and sum to less
   than one.
2. For some $q\ge1$ and nonempty residue sets $S,T$ modulo $q$, let
   $P_q(S)$ denote the positive integers in the classes $S$. Then
   $A\sim P_q(S)$ and $B\sim P_q(T)$. The set
   $W=(R_q(A)+T)\cup(S+R_q(B))$ has size $|S|+|T|$. In each residue outside
   $W$ the section of $(A\setminus P_q(S))+(B\setminus P_q(T))$ has
   density zero.
3. In either order the distinguished sections are a nonempty set $U$ of
   density zero and a set $V$ of density strictly between zero and one.
   A singleton $U$ suffices. Otherwise put $D=U-\min U$, $g=\gcd D$.
   Require $V+g\sim V$ and, if $U$ is infinite, density zero of
   $((D/g)+V_r)\setminus V_r$ for each section $V_r$ of $V$ modulo $g$.

The last tests in 2 and 3 use the equivalent density form of (3.3). The
paper packs disjoint intervals of output indices among the first $N$.
Their maximum total length in integer points is between one third and
all of the size of the union. Thus the tests still ask about densities
of particular sums of exceptional elements.

**Proof pointer.** The overview uses Kneser's theorem at $\gamma=s$.
Section 4 uses local inverse theorems and limits of residue counts to
obtain the circle case or a summand periodic up to density zero. Comparing
the density supplied by fixed translates with $s$ separates cases 2 and 3.

**Read status.** Claims checked against the printed statement, its
definitions and the Lean conclusion. The proof outline was read. The
full argument and Lean proofs were not verified.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0335/_index|Problem 335]] for
  arbitrary
  positive-density pairs.
