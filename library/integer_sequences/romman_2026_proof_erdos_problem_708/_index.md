---
name: integer_sequences/romman_2026_proof_erdos_problem_708
desc: |
  Ali Romman claims the uniform bound of two selections per input in
  Problem 708, for signed intervals. His Lean development also gives the
  earlier asymptotic bound.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/romman_2026_proof_erdos_problem_708

[[integer_sequences/_index|..]]

[[integer_sequences/romman_2026_proof_erdos_problem_708/pointwise_resolution|pointwise_resolution]]: States that twice the input size suffices for every integer shift, with
no lower bound on the size of the nonempty input set.

[[integer_sequences/romman_2026_proof_erdos_problem_708/resolution|resolution]]: States the uniform asymptotic upper bound for intervals of either sign
and all input sets of sufficiently large cardinality.

***

Ali Romman, *Proof of Erdős Problem 708*, Lean 4 development,
[aliromman/math v1.1.0](https://github.com/aliromman/math/tree/v1.1.0/conjectures/ErdosSuranyi708),
29 November 2026. The two bounds appear separately in
[pull request 120](https://github.com/aliromman/math/pull/120).
The [Zenodo record](https://doi.org/10.5281/zenodo.25175210) names Romman
and credits OpenAI Codex with assistance. The README credits GPT-6.2 Astra
with discovery and identifies finite separation and rounding arguments
adapted from Haoyu Chen's Lean development.

**The bounds.** The 27 November
[[integer_sequences/romman_2026_proof_erdos_problem_708/resolution|asymptotic argument]]
samples prime factors with probability below one half. The 28 November
[[integer_sequences/romman_2026_proof_erdos_problem_708/pointwise_resolution|pointwise argument]]
uses a matching and averaging with probability one half. The release gives
the asymptotic conclusion directly from the pointwise one.

**License.** The repository's `LICENSE` at v1.1.0 gives Apache 2.0. Zenodo
lists CC BY 4.0 for the accompanying note. Both were read 2026-12-20.
No file of this source is held.

**Read status.** Claims checked in `Statement.lean` and `Proof.lean` at
the two revisions and the release. The README, proof entry points and
axiom lists were read for scope. No proof was verified or replayed.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] asks for the two
  bounds with inputs at least two and arbitrary integer intervals.
