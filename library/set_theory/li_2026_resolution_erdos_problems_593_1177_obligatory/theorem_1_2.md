---
name: set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2
title: "Theorem 1.2 (p. 2): for every uncountable kappa a linear triple system of chromatic number exactly kappa, with at most 2^(2^mu) vertices when kappa = mu^+"
desc: |
  Li constructs a linear triple system of each uncountable chromatic
  number, with at most $2^{2^\mu}$ vertices for chromatic number $\mu^+$.
created: 2026-10-08T17:32:36Z
updated: 2026-12-22T03:39:11Z
---

***

## Statement

Chromatic number is the weak chromatic number (no monochromatic edge), and
a triple system is linear when two distinct edges share at most one vertex
(pp. 3--4). The argument is in ZFC.

**Theorem 1.2** (p. 2). There is a linear triple system of weak
chromatic number exactly $\kappa$ for each uncountable cardinal
$\kappa$. When $\kappa=\mu^+$ one can achieve this on at most
$2^{2^\mu}$ vertices.

In the body the successor case is Theorem 6.14 (p. 19), for $\kappa=\mu^+$
with $\mu$ infinite, and the general case is Corollary 6.16 (p. 19).

## Proof pointer

Section 6 (pp. 14--20). Put $\rho=2^\mu$, $R=\rho^+$ and $\Lambda=2^\rho$.
The input is the Erdős--Galvin--Hajnal property $P$ for the generalized
Specker graph $GS_2(\rho)$ (Theorem 6.3, p. 15): one edge labelling by
$\rho$ labels such that every colouring with fewer than
$\delta(\rho)=\min\{\delta:\rho^\delta>\rho\}$ colours has one colour class
containing an edge of every label; here $\kappa\le\delta(\rho)$, and
monotonicity (Lemma 6.2, p. 15) gives the property for fewer than $\kappa$
colours. A transfinite recursion over $R$ levels of size $\Lambda$
(Lemma 6.9, p. 17) installs many
disjoint labelled copies of this graph for every admissible reservoir of
earlier vertices. For each edge whose label has a nonempty reservoir
set, the construction joins the edge to an apex in that set. Within
one copy the apexes are distinct. Lemma 6.10 (p. 17) proves linearity,
Lemma 6.11 (p. 18) gives a colouring with $\kappa$ colours, and
Lemmas 6.12 and 6.13 (pp. 18--19) show that a colouring with fewer than
$\kappa$ colours leaves a monochromatic triple. The vertex count is
$R\cdot\Lambda=2^{2^\mu}$. For a limit $\kappa$, Corollary 6.16 takes the
disjoint union of the systems $L_{\kappa_i}$ over uncountable successor
cardinals $\kappa_i$ cofinal in $\kappa$ (Lemma 6.7, p. 16).

**The use of Lemma 6.12.** A large color class $C_a$ has at least
$\rho$ vertices. Lemma 6.12 states $X_{i_a}\subseteq C_a$ for the
label assigned to each such class. That inclusion allows the empty set,
in which case the construction gives no apex for the label. The proof
on pp. 18–19 chooses $\rho$ points of $C_a$ outside one fixed rank
color class for each large $a$. Lemma 6.13 uses those very witnesses.
On the chosen copy every color is large, and one color $a$ sees an
edge of every label. The edge of label $i_a$ then has its apex in
$C_a$, giving a monochromatic triple.

## Read depth

Proof verified for Theorem 1.2 through Theorem 6.14 and Corollary 6.16
in the
[[../wiki/problems/set_theory/E1177/claims/evidence/verify/whole_claim/_index|graded review for Problem 1177]].
The review uses the proof of Lemma 6.12 as specified above. It checks
the statement and application of the external labeling theorem.

## Dependencies

Erdős, Galvin and Hajnal (1975),
[[set_theory/erdos_1975_set_systems_having_large_chromatic_number/corollary_9_7|Corollary 9.7]],
give property $P$ for $GS_n(\rho)$ for $1\le n<\omega$. Li's Appendix
A.3 gives the narrower range $1<n<\omega$. Both cover $n=2$. For
$0<\theta\le\mu$ one has $(2^\mu)^\theta=2^\mu$, so the threshold
$\delta(\rho)$ is at least $\mu^+$, with equality allowed (p. 16).

**Source.** Eric Li, A Resolution of Erdős Problems 593 and 1177:
Obligatory Triple Systems and Exact Spectra, arXiv:2606.24882v1
(23 June 2026); the edition read is named on the
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/_index|source card]].

## Bears on

- [[../wiki/problems/set_theory/E1177/_index|Problem 1177]]: with
  $\kappa=\aleph_1=\aleph_0^+$ the theorem gives a linear triple system of
  chromatic number $\aleph_1$ on at most $2^{2^{\aleph_0}}$ vertices, the
  witness the paper uses for the problem's first assertion when $G$ is
  nonlinear and for the class $F_{T_0}(\aleph_1)$ in its second; see
  [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4|Corollary 1.4]].
