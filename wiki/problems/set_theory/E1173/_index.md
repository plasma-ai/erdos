---
name: problems/set_theory/E1173
title: Problem 1173
desc: |
  Under the generalized continuum hypothesis, a set mapping on
  $\omega_{\omega+1}$ can have values of size at most $\aleph_\omega$ and
  pairwise intersections of size below $\aleph_\omega$ but no free set of
  size $\aleph_{\omega+1}$.
tags:
- Set theory
- Combinatorics
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:30:34Z
---

# Problem 1173

[[problems/set_theory/_index|..]]

[[problems/set_theory/E1173/claims/_index|claims/]]: The 2 claim pages of Problem 1173, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Assume the generalised continuum hypothesis. Let

$$
f: \omega_{\omega+1}\to [\omega_{\omega+1}]^{\leq \aleph_\omega}
$$

be a set mapping such that

$$
\lvert f(\alpha)\cap f(\beta)\rvert <\aleph_\omega
$$

for all $\alpha\neq \beta$. Does there exist a free set of cardinality
$\aleph_{\omega+1}$?

**Status.** No.
[[problems/set_theory/E1173/claims/2026_12_05_gomez_motwani|Alex Gomez and Divij Motwani]]
prove that under the generalized continuum hypothesis (GCH) there is such
a map for which every set of size $\aleph_{\omega+1}$ contains distinct
$\alpha,\beta$ with $\beta\in f(\alpha)$.
[[problems/set_theory/E1173/claims/2026_11_10_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
made an earlier claim by a different construction.

**Source.** [erdosproblems.com/1173](https://www.erdosproblems.com/1173),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1173,
https://www.erdosproblems.com/1173.

**Formalization.** Gomez and Motwani's Lean theorem
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch|Erdos1173.under_GCH]]
proves the negative answer under GCH.
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/pull/9295)
records the negative statement and links their proof. Howe and coauthors
state the same conclusion in
[`Erdos1173.erdos_1173_negative`](https://github.com/Ghuffy1/erdos-1173).

## Current assessment

Gomez and Motwani assign a distinct sequence in $\aleph_\omega^\omega$
to each ordinal. For every finite $n$, fewer than $\aleph_\omega$ points
of $f(\alpha)$ fail to share the first $n$ terms of $\alpha$'s sequence.
For $\alpha\ne\beta$, choose $n$ so that the two prefixes differ. Every
point in $f(\alpha)\cap f(\beta)$ must be exceptional for at least one
of them, giving the strict intersection bound.

To meet each $Y$ of full size, the construction uses a diamond sequence
to guess $Y\cap\delta$. For some correct guess there is a later
$\alpha\in Y$ such that every finite prefix of its sequence occurs among
the sequences of points in $Y\cap\delta$. The choice for $f(\alpha)$
from that guess then gives a point of $Y$ below $\alpha$.

[[../library/set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1|Howe and coauthors]]
also use sequences. They enumerate all subsets of the sequence space of
size $\aleph_\omega$, including one dense in $Y$. Their paper
and [[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|Gomez and Motwani's Theorem 1]]
both claim that the single equality $2^{\aleph_\omega}=\aleph_{\omega+1}$
suffices. Gomez and Motwani's Lean theorem assumes full GCH, as the
question does.

## Known Results

Put $\mu=\aleph_\omega$ and $\lambda=\mu^+$. If
$A=\{x<\lambda:|f(x)|<\mu\}$ has size $\lambda$, transport $A$ by a
bijection to $\lambda$ and restrict each value to $A$.
[[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p359_free_set_lemma|Hajnal's Free Set Lemma]]
applies with bound $\mu<\lambda$ and gives a free set of size $\lambda$.
The lemma requires no regularity of $\mu$; neither GCH nor the pairwise
intersection hypothesis is needed for this subcase.

Consequently a counterexample must have at most $\mu$ vertices with smaller
values, and $\lambda$ vertices whose original values have size exactly
$\mu$. This does not imply that restricting the map to those vertices
preserves the size of every value. The distinction matters for any proposed
normalization. The example $f(\alpha)=\alpha$ on $\mu^+$ shows that
replacing the strict bound in Hajnal's lemma by $\le\mu$ is impossible:
it has no free pair. It fails the pairwise intersection hypothesis here and
is not a counterexample to the problem.

Three Zenodo abstracts by Yi Yu dated 1 December 2026 describe necessary
conditions for a counterexample. They concern large intersections of the
images with successive intervals, first for
[points of high cofinality](https://zenodo.org/records/24715703),
then for sequences of
[regular length](https://zenodo.org/records/24731441) and
[arbitrary ordinal length below a singular cardinal](https://zenodo.org/records/24731449).
Only the abstracts were read.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/_index|kunen_2013_impact_paul_erdos_set_theory]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p359_free_set_lemma|kunen_2013_impact_paul_erdos_set_theory / theorem_p359_free_set_lemma]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/_index|erdos_1974_unsolved_solved_problems_set_theory]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/problem_35|erdos_1974_unsolved_solved_problems_set_theory / problem_35]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/theorem_p278_shelah|erdos_1974_unsolved_solved_problems_set_theory / theorem_p278_shelah]]
- [[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/_index|gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set]]
- [[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set / theorem_1]]
- [[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch|gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set / under_gch]]
- [[../library/set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/_index|howe_et_al_2026_set_mapping_small_intersections_no_large_free_set]]
- [[../library/set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/corollary_3_1|howe_et_al_2026_set_mapping_small_intersections_no_large_free_set / corollary_3_1]]
- [[../library/set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1|howe_et_al_2026_set_mapping_small_intersections_no_large_free_set / theorem_1_1]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]

<!-- END problem library links -->
