---
name: problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on Taylor's conjecture
desc: |
  Howe, Huffman, Kohlmeyer and Kruer construct a graph of chromatic
  number $\aleph_1$ that rules out all $m>2^{\aleph_0}$. They formalize
  the continuum bound and the negative answer in Lean.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-11-11
submitted: null
links:
- url: https://github.com/TheJustinSunPrize/awards/pull/5561
  kind: discussion
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos736-jsp/tree/9a07b93bc7466a489650c3951e0642689c5d8bc5
  kind: formalization
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos736-jsp/tree/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59
  kind: formalization
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos736-jsp/blob/9a07b93bc7466a489650c3951e0642689c5d8bc5/paper/erdos736.pdf
  kind: preprint
  date: 2026-11-11
- url: https://hexagonmath.org/abs/2611.00746v1
  kind: preprint
  date: 2026-11-20
- url: https://hexagonmath.org/pdf/2611.00746v1
  kind: preprint
  date: 2026-11-20
created: 2026-12-20T02:39:15Z
updated: 2026-12-22T04:15:20Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer construct a graph $G$ with
$\chi(G)=\aleph_1$ such that $\chi(H)\le2^{\aleph_0}$ whenever every
finite subgraph of $H$ occurs in $G$. The four authors share equal credit
for the mathematics and the Lean formalization. Grant Huffman led the
submission. They acknowledge assistance from ChatGPT and Codex.

**Covers.** This one $G$ rules out every $H$ with the required finite
subgraphs and chromatic number exactly $m$ for any $m>2^{\aleph_0}$.
Taking the cardinal successor $m=(2^{\aleph_0})^+$ disproves the universal
assertion in [[problems/graph_coloring/E0736/_index|Problem 736]].
No continuum hypothesis is needed.

**Depends on.** In the formalization of
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|Theorem 1.1]]
the authors prove the uniform bound in `Erdos736.full_solution` and
negate the whole conjecture at $\aleph_1$ in `Erdos736.erdos_736`.
They build on Chris Lambie-Hanson's construction and prove the required
properties of the graph and the compactness argument within Lean.

**Formalization.** Copies are injections on all vertices that preserve
edges and allow extra edges. Testing finite restrictions of $H$ suffices
because each finite copy in $H$ factors through the restriction to its
image. Both theorems hold in any Lean universe, with no further size
bound on $G$ or $H$. They do not assert that a chosen witness still
works on passing to a larger universe.

**Dating.** The manuscript bears the date 10 November 2026. The first
public posting located is Justin Sun Prize pull request 5561, opened on
11 November 2026. Hexagon published version 1 on 20 November.

**Sources examined.** The assessment covered erdosproblems.com and its
discussion, the community database, the Crossref and arXiv records for
Komjáth and Shelah, the prize submission, both manuscript editions and
the Lean project. Hexagon describes the text as primarily AI-generated
and reports that no human has checked and understood any part of it.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the
[pinned development](https://github.com/Ghuffy1/erdos736-jsp/tree/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59)
offline on Lean `v4.34.0`. Comparator accepted both targets against
Plasma AI's `Challenge.lean`. The
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/replay_receipt|replay receipt]]
records kernel replay of each full dependency closure from an empty
environment. Both target types and all statement dependencies matched.
The only axioms were `propext`, `Classical.choice` and `Quot.sound`.

A fresh GPT-6 reviewer found
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/report|both statements faithful]]
and checked the deduction at the successor of the continuum. A distinct
GPT-6 grader in a fresh context
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. Acceptance covers the two graph statements. The paper
works in ZFC. The checks do not establish formal derivability from the
ZFC axioms or independently verify the written proof.
