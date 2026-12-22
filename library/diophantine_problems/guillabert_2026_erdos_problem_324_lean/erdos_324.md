---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324
title: Erdos324.erdos_324
desc: |
  Guillabert proves that some integer polynomial has distinct sums
  on the pairs $0\le a<b$, with no hypothesis.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:30:42Z
---

***

## Statement

**`Erdos324.erdos_324`** in
[`Solution.lean`](https://github.com/max-otc/crx-erdos-324/blob/a148f3fc5e2266efb9165090f3c212a829d59a43/Solution.lean)
of
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/_index|Guillabert's development]].
Guillabert states that there is an $f\in\mathbb Z[X]$ such that the map
$(a,b)\mapsto f(a)+f(b)$ is injective on the pairs of natural numbers
with $a<b$, zero included. The theorem takes no hypothesis.

## Proof pointer

The file applies `minimal_four_term_exception` from OpenAI's Vojta
development through `Four.exists_four_off_lines` and
`Four.four_power_bound`. In `FourPowers.lean`, the proof of
`of_four_power_bound` chooses $(X+1)^n$ for one large odd $n$. A
collision on different pairs would give a tuple $Y$ of four signed
bases with logarithmic height $h(Y)\ge\log 2$. The four-term bound
gives $nh(Y)\le4ch(Y)+C$ with $c,C$ independent of $n$ and $Y$.
The proof chooses $n>4c$ with $(n-4c)\log 2>C$ to rule this out.

**Read status.** Claims checked against `Solution.lean`. The choice of
polynomial and contradiction were read in `FourPowers.lean` and the README.

**Standing.** Accepted as formalized for existence. On 2026-12-22
Plasma AI rebuilt Guillabert's registered version 2 on Lean `v4.35.0-rc2`.
Comparator accepted the solution and the
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/replay_receipt|kernel replay]]
checked its entire dependency closure. The
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the Statement above. The theorem does not specify
the witness. The review leaves the odd-power construction unassessed.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] asks for
  exactly this injectivity on strict pairs.
