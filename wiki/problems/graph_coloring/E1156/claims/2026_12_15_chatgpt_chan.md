---
name: problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan
title: ChatGPT and Chan on the lower bound in the Zigzag Conjecture
desc: |
  The lower bound on concentration width in Chan's revision of the
  paper by ChatGPT and Chan gives a negative answer to the first
  question and a positive answer to the second.
authors:
- ChatGPT
- CHAN TIN PING
status: accepted
claim: answered
scope: full
evidence:
- reviewed
published: 2026-12-15
submitted: null
links:
- url: https://github.com/ChanTinPing/QRS/blob/e3a21c59f07c6683a72cd44319a7de598ff9e266/papers/zigzag/zigzag.pdf
  kind: preprint
  date: 2026-12-15
- url: https://github.com/ChanTinPing/QRS/blob/e3a21c59f07c6683a72cd44319a7de598ff9e266/papers/zigzag/proof-supplement.pdf
  kind: preprint
  date: 2026-12-15
- url: https://github.com/ChanTinPing/QRS/blob/e3a21c59f07c6683a72cd44319a7de598ff9e266/lean/lean-4.34.1/proofs/zigzag/ZigzagConjecture10.lean
  kind: formalization
  date: 2026-12-15
- url: https://hexagonmath.org/2612.04864v1
  kind: preprint
  date: 2026-12-20
- url: https://hexagonmath.org/pdf/2612.04864v1
  kind: preprint
  date: 2026-12-20
created: 2026-12-22T08:53:35Z
updated: 2026-12-22T08:53:35Z
---

***

**Claim.** For $G_n\sim G(n,1/2)$ and each fixed $\varepsilon>0$,
the largest probability of finding $\chi(G_n)$ in any closed interval
of length $n^{\lambda(n)-\varepsilon}$ tends to zero as $n\to\infty$.
Here $\lambda(n)$ is the exponent of the Zigzag Conjecture, always at
least $1/4$.

**Covers.** Both questions of
[[problems/graph_coloring/E1156/_index|Problem 1156]]. Each point of a
deterministic set of at most $C$ values can be covered by one such
interval. For fixed $C$ the union bound gives probability $o(1)$
uniformly over all these sets, even if the points are far apart.
For $0<d<1/4$, choose $0<\varepsilon<1/4-d$. Then
$2n^d\le n^{\lambda(n)-\varepsilon}$ for all large $n$. For any
$\omega(n)\to\infty$ eventually bounded by $n^d$, the probability of
lying within $\omega(n)$ of any $f(n)$ therefore tends to zero uniformly
over centers. It is strictly below $1/2$ at every sufficiently large
order.

**Depends on.**
[[../library/graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|Theorem 1 (B)]]
of the Hexagon version. The two deductions above use only this lower
bound on the concentration width.

**Dating.** The [first QRS paper](https://github.com/ChanTinPing/QRS/blob/e3a21c59f07c6683a72cd44319a7de598ff9e266/papers/zigzag/zigzag.pdf),
§1 (B), p. 1, names ChatGPT and CHAN TIN PING.
[GitHub activity](https://api.github.com/repos/ChanTinPing/QRS/activity?per_page=100)
dates the push to 15 December 2026 at 09:01:07 UTC.
The [20 December revision](https://hexagonmath.org/pdf/2612.04864v1#page=1)
lists CHAN TIN PING alone. Its footnote credits Chan with initiating and
framing the research and ChatGPT and Codex with the mathematics, proofs,
formalization, writing and revision. Hexagon records the text as
primarily AI-generated and reports no part checked and understood by
a human.

**Acceptance.** Plasma AI accepted the written proof of Theorem 1 (B)
in Hexagon 2612.04864v1 and both applications on 22 December 2026 UTC.
The independent mathematical reviewer (GPT-6)
[[problems/graph_coloring/E1156/claims/evidence/verify/zigzag/report|reported]]
**refutation-failed** for each. A separate mathematical grader (GPT-6)
[[problems/graph_coloring/E1156/claims/evidence/verify/zigzag/grade|graded the report]]
**PASS**. They worked in separate fresh contexts. The
[[problems/graph_coloring/E1156/claims/evidence/verify/zigzag/_index|review record]]
identifies the frozen subject and source extracts. Acceptance excludes
the earlier QRS proof, the upper bound (A) as a separate result and
the formal proof. The December proof uses the matching sum of
[[problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
and derives the needed comparisons in Parts V–XI.

**Qualification.** On p. 37, VI §4, for positive $y$ the grade replaces
the strict comparison by “only arises where $|\log\tau|\ge .99L-O(1)$”.
Since $\tau=y/x$, $x\asymp n$ and $L=\log n$, this follows from
$y<n^{.01}$. It gives $\sqrt L=o(|\log\tau|)$, so the term
$O(y\sqrt L)$ in VI (5) is absorbed and VI (8) follows as printed.

**Formalization.** The [Lean 4.34.1 file linked by the paper](https://github.com/ChanTinPing/QRS/blob/9c3b4b25c7747c0ae102302ed40efbe4feb8f6d3/lean/lean-4.34.1/proofs/zigzag/ZigzagConjecture10.lean)
declares `Response.Zigzag.zigzag_lower`. Its
[statement](https://github.com/ChanTinPing/QRS/blob/9c3b4b25c7747c0ae102302ed40efbe4feb8f6d3/lean/lean-4.34.1/Response/Zigzag/Model.lean)
uses the uniform law on labeled simple graphs and allows every
deterministic sequence of real left endpoints. Choosing intervals
whose probabilities are within $1/n$ of the supremum at each order
gives the stated uniform bound. Page 7 distinguishes the written
normal approximations from the formal argument for short intervals.
The Lean proof has not been replayed here and supplies no acceptance
evidence.
