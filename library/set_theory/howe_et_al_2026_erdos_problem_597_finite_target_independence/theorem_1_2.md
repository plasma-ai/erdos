---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2
title: Theorem 1.2 on finite targets under CH and Martin's axiom
desc: |
  The relation fails for one fixed finite $K_4$-free graph under the
  continuum hypothesis and holds for every finite graph under Martin's
  axiom for $\aleph_1$ dense sets.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.**
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.2, Sections 4–7.

**Statement.** There is a fixed finite $K_4$-free graph $H_0$ such that
the continuum hypothesis gives
$\omega_1^2\not\to(\omega_1\omega,H_0)^2$. Under
$\mathrm{MA}_{\aleph_1}$ we have
$\omega_1^2\to(\omega_1\omega,H)^2$ for every finite graph $H$, even
without the clique restriction of
[[../wiki/problems/set_theory/E0597/_index|Problem 597]]. Blue copies
need only preserve edges.

**The sparse graph under CH.** A pattern is a countable set of points
$(r,s)$ with $r<s$ occupying infinitely many rows, with infinitely many
points in each occupied row. Under the continuum hypothesis (CH),
$(\aleph_1)^{\aleph_0}=\aleph_1$, so §4 lists all patterns in a sequence
of length $\omega_1$. Fix injections $e_t:t\to\mathbb N$ for $t<\omega_1$.
At $(a,b)$ consider patterns of index below $b$ lying entirely in
$a<r<s<b$. List these in length at most $\omega$, so each step has
only finitely many predecessors. Choose one outgoing neighbor per
pattern as follows.

- Use a fresh row $r$. For each previously selected row $t>r$, require
  $e_t(r)$ to exceed $e_t(a)$ and $e_t(u)$ for all previously selected
  rows $u<t$. Injectivity excludes only finitely many rows.
- Avoid the outgoing neighborhoods of previously selected points in
  rows below $r$. Their second coordinates are below $b$, so recursion
  on $b$ has already defined them. Each excludes at most one point in
  the chosen row.

Color the selected pairs blue. A set of type $\omega_1\omega$ has
infinitely many uncountable slices by the row argument of
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1|Theorem 1.1]].
After the first such row take countably infinitely many of the others
and countably infinitely many points above the diagonal in each. The
resulting pattern's coordinates and index have a common bound below
$\omega_1$. The first slice supplies a point above that bound, hence a
blue pair within the set.

**Ordered obstruction.** Let $F$ be the complete tripartite graph with
parts $\{x,p\},\{y,z\},\{q,w\}$ and order $x<y<p<q<z<w$. Suppose the
image rows $r_v$ increase strictly in this order. Adjacent outgoing
neighbors must be selected in reverse row order by the avoidance rule.
Thus at $x$ the selections of $w,z,q,y$ occur in that order. The rank
rule at the choice of $y$ gives $e_{r_w}(r_z)<e_{r_w}(r_y)$. But the
triangles $ypw$ and $pzw$ force

$$
e_{r_w}(r_y)<e_{r_w}(r_p)<e_{r_w}(r_z).
$$

Indeed in each triangle the lowest row selects the highest before the
middle, making the middle rank exceed the lowest in the injection of
the highest row. This contradiction excludes the ordered copy.

**One fixed finite target.** Section 6 proves the needed instance of the
Nešetřil–Rödl ordering property by a probabilistic argument.
Choose six-sets of $[n]$ independently with probability $p=n^{-19/4}$.
Mark one set from each pair sharing two or more vertices and from
each triple with three distinct witnesses to the pairwise intersections.
Delete all marked sets. Each of the two or three six-sets needs four
further entries once the witnesses are chosen. The two expected losses
are thus at most $n^{10}p^2$ and $n^{15}p^3$.
The
[[../wiki/problems/set_theory/E0597/claims/evidence/verify/whole_claim/report|review]]
sets $n=2^{144}$ and $p=2^{-684}$, so some outcome retains

$$
m\ge n^{5/4}(1/46080-2^{-108}-2^{-72})
 \ge n^{5/4}/92160>720\cdot145n
$$

sets, using $\binom n6\ge(n/2)^6/720$. Label each independently and
uniformly by $F$ and take the union of the resulting graphs. Every pair
lies in at most one support. A triangle using three supports would give
a deleted triple.
Thus each triangle lies in one support. Two triangles sharing an edge
must use the same support, ruling out $K_4$ since $F$ is tripartite.

For a fixed linear order the labels on each support occur in the desired
order with probability $1/720$, independently even at shared vertices.
Since $(720/719)^{720}>2$ and $n!\le n^n$, the chance of missing any
order is at most $n!(719/720)^m<2^{144n-145n}<1$.
The first suitable graph in lexicographic order of its adjacency bits
therefore fixes $H_0$ on an ordinary finite domain in ZFC. This is
independent of CH despite the placement of §6 after §4. Order a proposed
blue copy by rows, breaking ties arbitrarily. It contains an ordered
$F$. Consecutive vertices of $F$ are adjacent, so their rows strictly
increase, contradicting the obstruction.

**Martin's axiom.** Section 7 invokes
[[set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|Baumgartner's partition theorem]]
as Theorem 3.5(a). The review checked the implication in
[[set_theory/chen_2018_cardinal_characteristics_continuum_partitions/_index|Chen, Garti and Weinert]],
arXiv:1801.00238v1, p. 5 and [989Ba] on p. 25. Under
$\mathrm{MA}_{\aleph_1}$, for every natural $n$,

$$
\omega_1\omega\to(\omega_1\omega,n)^2.
$$

Restrict to the first $\omega$ rows. A red set retains its order type,
and a blue clique of size $n$ contains every $n$-vertex graph, including
isolated vertices. The empty graph embeds directly.

The axiom applies to every nonempty poset with the countable chain
condition and at most $\aleph_1$ dense sets. Neeman's definition in
§4.3, p. 26, uses families of size $\aleph_1$. For a smaller family a
descending sequence meeting each dense set generates a filter by upward
closure. A single condition suffices for an empty family.

**Read status.** Proof verified for both implications by the
[[../wiki/problems/set_theory/E0597/claims/evidence/verify/whole_claim/grade|graded review]]
of 22 December 2026. The secondary source gives the full quantified
premise. Baumgartner's chapter, the precise theorem number and the
original proof were unavailable for direct checking.

**Formalization.** The Lean file
`formal/single_file_conditional/Erdos597.lean` gives a separate argument
from `MartinAxiomAlephOne` via weak independent rows in
`finite_partition_under_MA`. The statement was read on 20 December 2026.
The review covers only the written argument.
