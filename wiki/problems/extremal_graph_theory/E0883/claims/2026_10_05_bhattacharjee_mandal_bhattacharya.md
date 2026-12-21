---
name: problems/extremal_graph_theory/E0883/claims/2026_10_05_bhattacharjee_mandal_bhattacharya
title: The odd-cycle assertion for sufficiently large orders
desc: |
  Bhattacharjee, Mandal and Bhattacharya claim the odd-cycle assertion
  for all sufficiently large $n$ in a paper and a Lean development.
authors:
- Deep Bhattacharjee
- Priyabrata Mandal
- Shounak Bhattacharya
status: claimed
claim: proved
scope: partial
settles: [odd_cycles]
published: 2026-10-05
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.23151794
  kind: formalization
  date: 2026-10-05
- url: https://doi.org/10.5281/zenodo.23152776
  kind: preprint
  date: 2026-10-05
- url: https://github.com/anaxia-research/erdos-sar
  kind: code
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Deep Bhattacharjee, Priyabrata Mandal and Shounak Bhattacharya
claim that for every sufficiently large integer $n$, if
$A\subseteq\{1,\ldots,n\}$ and
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$,
then $G(A)$ contains a cycle of each odd length $3\le L\le n/3+1$.

**Covers.** The part `odd_cycles` in the modified Statement of
[[problems/extremal_graph_theory/E0883/_index|Problem 883]].
The claim leaves out small orders and the tripartite question.
[[problems/extremal_graph_theory/E0883/claims/2026_07_27_della_pietra|Della Pietra]]
claimed the same large-$n$ conclusion in July.

**Depends on.**
[[../library/extremal_graph_theory/bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy/theorem_1_1|Theorem 1.1]],
read at claims checked. The argument uses residue-class estimates and
different constructions according to how many even numbers coprime to
three are missing.

**Formalization.** In version 1.0.1, `ErdosSar.question1` has type
`Question1`, with a threshold existentially quantified before $n$ and
$A$. The paper acknowledges Claude's assistance with coding.

**Dating.** The
[first Zenodo record](https://doi.org/10.5281/zenodo.23151794),
created at 05:05 UTC on 5 October 2026, states the result. Version 1.0.1
followed at 05:30 UTC the same day.

**Standing.** Claimed. The authors report a Lean proof. No independent
proof check, build or replay was made here.
