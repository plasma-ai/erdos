---
name: divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887
desc: |
  Koch claims an eventual upper bound of four near the square root.
  The Lean companion takes a reconstruction hypothesis. The claimed bound
  conflicts with constructions reporting five divisors.
license: CC-BY-4.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887

[[divisors/_index|..]]

[[divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/corollary_1_2|corollary_1_2]]: Koch claims that for every fixed $C>0$ all sufficiently large $n$ have
at most four divisors in the open fourth-root interval.

***

Jarek Koch, *The Eventual Four-Divisor Bound for Erdős Problem 887:
Root-band reconstruction and a $K_5$ interval-overload obstruction*,
[Zenodo 20651083](https://doi.org/10.5281/zenodo.20651083), June 2026.
The [Lean companion](https://github.com/jarekkoch-hub/erdos887-lean)
has archived releases [1.0.0](https://doi.org/10.5281/zenodo.20586442)
and [1.1.0](https://doi.org/10.5281/zenodo.20693472).

**Digest.** The manuscript claims that five divisors in the prescribed
window for unbounded $n$ would force incompatible conditions on the ten
pairwise ratios. The Lean result takes an additional hypothesis on the
reconstruction of this configuration. The bound conflicts with
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|Bowes's claimed examples]]
even at a single fixed coefficient, for instance $C=5$.

**License.** The Zenodo records read on 2026-12-20 give CC-BY-4.0 for
the manuscript and MIT for both companion releases. No file of this
source is held.

**Read status.** Claims checked. Read the manuscript's opening account,
the final deduction of Corollary 1.2 and the Lean conclusions with their
hypotheses on 2026-12-20. No proof verification or build.

**Bears on.**
[[divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/corollary_1_2|Corollary 1.2]]
would answer [[../wiki/problems/divisors/E0887/_index|Problem 887]] with
$K=4$.
