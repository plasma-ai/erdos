---
name: additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim the sharp asymptotic size of
  quasi-Sidon subsets of intervals in terms of the infimum of normalized
  convolution peaks over finite rational probability vectors.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets

[[additive_bases/_index|..]]

[[additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/theorem_1|theorem_1]]: The authors claim a sharp quasi-Sidon coefficient in terms of the
infimum of normalized peaks of discrete convolution squares.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[An elementary proof of the sharp bound for quasi-Sidon sets](https://github.com/Ghuffy1/Erdos840/blob/351b9cd5c3274aa1e5760791052657e1440b029c/paper/Erdos840.pdf),
12 December 2026, with
[Lean development](https://github.com/Ghuffy1/Erdos840/tree/8814a1ad1731b0eff3a4da746f4aab1c533fe97b).
The authors credit OpenAI Codex with assistance on the construction,
exposition and formalization.

**Result.**
[[additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/theorem_1|Theorem 1]]
claims a sharp coefficient of $\sqrt N$ for
[[../wiki/problems/additive_bases/E0840/_index|Problem 840]].
The authors acknowledge Davis's earlier argument. Their construction uses
blocks of digits to control differences and encodes induced matchings by
integers. The upper bound works directly with finite probability vectors.

**License.** The repository's
[source notes](https://github.com/Ghuffy1/Erdos840/blob/351b9cd5c3274aa1e5760791052657e1440b029c/NOTICE.md)
give Apache 2.0 for the predicate and signature adapted from
formal-conjectures. The notes give no grant for the authors' own work,
and no license was found on the paper, read 2026-12-20. No file of this
source is held.

**Read status.** Claims checked against Theorem 1 and the Lean conclusions
on 2026-12-20. Neither proof was verified.
