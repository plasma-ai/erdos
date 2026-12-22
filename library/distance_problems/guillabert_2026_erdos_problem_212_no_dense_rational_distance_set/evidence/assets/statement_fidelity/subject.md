# Mathematical subject for Problem 212

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-19-000062-v1, max-otc/crx-erdos-212 at 730fd86d540a676e68fb07e9af8e95a85a53518d, archive member Challenge.lean.
Target Erdos212.not_erdos_212.

# wiki/problems/distance_problems/E0212/_index.md

**Statement.** Is there a dense subset of $\mathbb{R}^2$ such that all pairwise
distances are rational?

# wiki/problems/distance_problems/E0212/claims/2026_12_13_guillabert.md

**Claim.** Max Guillabert claims a Lean formalization of the negative
answer to [[problems/distance_problems/E0212/_index|Problem 212]].
No dense subset of $\mathbb C$ has rational distances between every
pair of distinct points.

# library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212.md

## Statement

Guillabert states that there is no dense $S\subseteq\mathbb C$ such that
$|z-w|\in\mathbb Q$ whenever $z,w\in S$ are distinct. The theorem has no
hypothesis. Its type negates `Erdos212.erdos_212` in Formal Conjectures.
