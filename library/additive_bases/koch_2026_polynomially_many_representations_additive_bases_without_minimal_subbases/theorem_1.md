---
name: additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1
title: Koch's Theorem 1 on bases without minimal subbases
desc: |
  Koch constructs bases with polynomially many representations, exactly
  the cofinite subsets as subbases and any prescribed positive integer
  as the lower limit of the maximum disjoint count.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T15:17:49Z
---

***

**Source.**
[[additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/_index|Koch]],
version 2.0, p. 1, Theorem 1.

**Statement.** Fix integers $k\ge3$, $d\ge1$ and a real number
$0<\gamma<1/(k-1)$. There is a set $A$ of positive integers such that
for every sufficiently large $n$ at least $n^\gamma$ distinct $k$-element
subsets of $A$ have sum $n$. Consider sums of exactly $k$ distinct terms,
exactly $k$ terms allowing repeats, or one to $k$ terms allowing repeats.
For each convention the same $A$ has the following properties.

- A subset $B\subseteq A$ represents all sufficiently large integers
  if and only if $A\setminus B$ is finite. The threshold may depend
  on $B$.
- The maximum number of representations of $n$ whose sets of summands are
  pairwise disjoint has lower limit $d$ as $n\to\infty$.

Infinitely many integers require all $k$ terms even with repetition.
Thus the order is exactly $k$. No subbasis is minimal, since deleting
one more element leaves a cofinite subset.

**Read depth.** Proof verified for Theorem 1 in
[version 2.0](https://doi.org/10.5281/zenodo.24667305).
The
[[../wiki/problems/additive_bases/E0870/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
and its
[[../wiki/problems/additive_bases/E0870/claims/evidence/verify/whole_claim/grade|independent grade]]
cover the argument on pp. 1–6 through the end of the proof in §5
and its application to Problem 870 when all representations count.
In Lemma 2 the proof uses finite lists of integer coefficients.
Only the all-ones case is needed here.
The reviewer's separate check for real coefficients goes beyond that
application. No sample computation is a premise.

## Proof pointer

**Random set (§2).** Choose $(1+\gamma)/k<\theta<1/(k-1)$ and
$\beta=k\theta-1>\gamma$. Include each positive integer $x$
independently with probability $x^{\theta-1}$. Lemma 2 gives at least
a positive constant times $n^\beta$ pairwise disjoint representations
of each sufficiently large $n$ by $k$ distinct terms in
$[n/(2k),2n/k]$. A lower-tail estimate gives the count, and a bound on
how many representations use one vertex permits a greedy selection.

**Prescribed sums (§§3–4).** Enumerate the $d$-element subsets $C_j$ of
the positive integers and choose widely separated integers $N_j$. At
$N=N_j$, Lemma 3 provides $\lceil N^\gamma\rceil$ rows of $k-1$ fresh
terms for each $c\in C_j$, each row summing to $N-c$. All these rows
are disjoint. Among terms prescribed through this stage, only a full row
and its corresponding $c$ can sum to $N$, even with shorter sums and
repetitions allowed.

For each other possible sum at $N$ using the random set, mark the
largest summand outside the prescribed terms. Lemmas 4–5 bound how
many disjoint representations of other integers are lost by deleting
marks. For several distinct unprescribed summands the sunflower lemma
controls overlaps, and a factorial moment bound handles disjoint
families. For a single such summand the proof counts possible residues
on dyadic intervals. The bounds hold simultaneously before deciding
which deletions to make.

**Final basis (§5).** After a finite initial segment, select $N_j$
exactly when all of $C_j$ is present. At each selected integer add the
rows and delete the marks. The changes lie in separated intervals,
so this decision agrees with $C_j\subseteq A$
in the final set. Each interval $[n/(2k),2n/k]$ meets at most one
interval of changes. Away from the selected integers the losses are
$o(n^\beta)$, leaving a growing family of disjoint representations.

At each selected integer the $d$ prescribed elements meet every
representation. Choosing one row for each gives $d$ disjoint
representations. There are infinitely many such integers because the
other sums already show that $A$ is infinite. Every infinite deletion
contains infinitely many entire $C_j$ and destroys every representation
at the corresponding integers. Every finite deletion eventually leaves
one prescribed summand and a complete row at each selected integer,
and at least one representation elsewhere.

## Dependencies

- **Claims checked.** Yufei Zhao, *Probabilistic Methods in
  Combinatorics*, MIT 18.226, Fall 2022,
  [lectures 16–17](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec16-17.pdf),
  Setup 8.1.1 (p. 115) and Theorem 8.2.2 (p. 121). Lemma 2 uses
  Janson's lower-tail inequality with $t=\mu/2$ and ordered pairs
  of distinct intersecting sets. Inclusion probabilities may differ.
- **Claims checked.**
  [[set_systems/erdos_1960_intersection_theorems_systems_sets/theorem_1|Erdős and Rado, Theorem I(i)]],
  pp. 85–86. Lemma 4 uses the finite case for sets of size at most
  $2k-1$. More than $K_0+2k-1$ sets with the same pairwise intersection
  suffice, where $K_0$ is the fixed bound in the probability estimate.

The review checked both statements and their uses. Their proofs are
outside its scope. The review gives the elementary bounds from Markov's
inequality and the first Borel–Cantelli lemma.

## Bears on

[[../wiki/problems/additive_bases/E0870/_index|Problem 870]]
counts all representations by at most $k$ terms. The strict count alone
eventually exceeds $c\log n$ for every fixed $c>0$. Since the maximum
disjoint count equals $d$ infinitely often, the construction leaves
[[additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/problem_3|Erdős and Nathanson's Problem 3]]
unresolved under the disjoint-count reading. The endpoint
$\gamma=1/(k-1)$ is also outside this theorem.
