---
name: graph_coloring/chan_2026_zigzag_conjecture_chromatic_number
title: "Chan: The Zigzag Conjecture for the chromatic number of $G(n,1/2)$"
desc: |
  Chan claims both bounds in the Zigzag Conjecture for the chromatic
  number of $G(n,1/2)$, revising the QRS paper by ChatGPT and Chan.
license: CC-BY-4.0
created: 2026-12-22T08:53:34Z
updated: 2026-12-22T09:14:11Z
---

# Chan: The Zigzag Conjecture for the chromatic number of $G(n,1/2)$

[[graph_coloring/_index|..]]

[[graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|theorem_1]]: For fixed $\varepsilon>0$, every interval of length $n^{\lambda(n)-\varepsilon}$
has vanishing probability for the chromatic number of $G(n,1/2)$,
uniformly over the location of the interval.

***

CHAN TIN PING, *The Zigzag Conjecture for the chromatic number of
$G(n,1/2)$*, [Hexagon 2612.04864v1](https://hexagonmath.org/2612.04864v1),
20 December 2026, 80 pages. This is the edition used here. The footnote
on p. 1 attributes the framing of the research to Chan and the arguments,
proofs, formalization and drafting to ChatGPT and Codex (OpenAI).

The paper claims both parts of the
[[graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/conjecture_10|Zigzag Conjecture]]
of Bollobás, Heckel, Morris, Panagiotou, Riordan and Smith. The lower
bound on the concentration width,
[[graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|Theorem 1 (B)]],
suffices for both questions of
[[../wiki/problems/graph_coloring/E1156/_index|Problem 1156]].

**Earlier version.** ChatGPT and CHAN TIN PING,
[*The zigzag of chromatic fluctuations in the dense random graph*](https://github.com/ChanTinPing/QRS/blob/e3a21c59f07c6683a72cd44319a7de598ff9e266/papers/zigzag/zigzag.pdf),
7 pages, and [proof supplement](https://github.com/ChanTinPing/QRS/blob/e3a21c59f07c6683a72cd44319a7de598ff9e266/papers/zigzag/proof-supplement.pdf),
70 pages, QRS, 15 December 2026. The bound in §1 (B), p. 1, corresponds
to Theorem 1 (B) in the revision. The supplement's Part IV §1, p. 15,
lists comparisons imported from
[[graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/_index|Howe, Huffman, Kohlmeyer and Kruer]].
The revision's Part IV §1, p. 21, points to its own Parts V–XI. Page 5
and Part V discuss the cost of conditioning on the family of independent
sets when a color class could be extended.

**Files and terms.** No source files are held. The Hexagon record, read
on 22 December 2026, lists CC BY 4.0 for the paper. The earlier QRS files
and the [linked Lean development](https://github.com/ChanTinPing/QRS/tree/9c3b4b25c7747c0ae102302ed40efbe4feb8f6d3/lean/lean-4.34.1/proofs/zigzag)
have no stated license in the repository as read that day.

**Read status.** Proof partially verified. On 22 December 2026 the
[[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/zigzag/_index|independently graded review]]
covered the complete written proof of (B) in the Hexagon version,
with the correction on p. 37 detailed on the result page. The separate
upper bound (A), the earlier proof and the Lean development are outside
that acceptance.
