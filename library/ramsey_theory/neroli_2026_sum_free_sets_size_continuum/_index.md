---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum
desc: |
  Assuming the consistency of ZFC, Ziyu Neroli proves independence of
  the statement that every sum-free subset of the reals admits a set
  of size continuum avoiding it together with all its pairwise sums.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T05:02:36Z
---

# ramsey_theory/neroli_2026_sum_free_sets_size_continuum

[[ramsey_theory/_index|..]]

[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/corollary_8_1|corollary_8_1]]: If ZFC is consistent, neither universal sum-free avoidance on the
reals nor its negation follows from ZFC.

[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/independence949|independence949]]: Claims that satisfiability of ZFC implies satisfiability both with
the first-order avoidance sentence and with its negation.

[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_2_2|theorem_2_2]]: Starting from the generalized continuum hypothesis, one forcing
preserves cardinals and cofinalities and supplies all three selection
properties for $\kappa=\aleph_{\omega_1}$.

[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_6_1|theorem_6_1]]: Relative to consistency of ZFC, a symmetric sum-free set with no
avoiding set of size continuum can exist at
$\mathfrak c=\aleph_{\omega_1}$.

[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3|theorem_7_3]]: Regularity of the continuum suffices for avoidance of any sum-free
subset of the reals.

***

Ziyu Neroli, *Erdos problem: Sum-free sets and the size of the continuum*,
[Zenodo 25158089](https://doi.org/10.5281/zenodo.25158089), 13 December
2026. The
[repository cited by Zenodo](https://github.com/OurGoldbachProofs/Our-Proof-Nero/tree/c1ab04a5faa7fb03c9980971342a0dcd84751a23)
and [Our-Erdos-Problems](https://github.com/Nero-17/Our-Erdos-Problems)
include a Lean development under the heading for Problem 949.

**License.** The Zenodo record, read 2026-12-20, lists CC BY 4.0. The
Lean folder includes separate licenses for material adapted from
Chucheng Xiang and Dominik-O22. No general license for Neroli's Lean
code was found. No file of this source is held.

**Digest.** The
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_2_2|preparatory forcing]]
supplies the coordinate data used in the
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_6_1|counterexample at a singular continuum]].
The paper also presents
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3|the regular case]],
crediting Dominik-O22. Together they give
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/corollary_8_1|independence from ZFC assuming its consistency]]
for [[../wiki/problems/ramsey_theory/E0949/_index|Problem 949]].
The
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/independence949|Lean statement]]
expresses the two conclusions by satisfiability of theories.

**Read status.** Proof verified for Theorems 2.2, 6.1 and 7.3 and
Corollary 8.1 in the written paper. The
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/_index|review and grade]]
cover pp. 1–21, with p. 3 beginning at §2. They identify the
standard set theory premises and the limits of their verification.
The Lean statements and closing steps were read on 2026-12-20
at statement depth. No build or replay was made here.
