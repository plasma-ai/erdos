---
name: problems/ramsey_theory/E0811/claims/2026_10_02_zhang_et_al
title: The Ansatz report on all cliques
desc: |
  Zhang et al. report constructions attributed to Ansatz that exclude
  every clique on at least four vertices from the answer set.
authors:
- Junyi Zhang
- Jinxi Yu
- Eric Hanchen Jiang
- Jiachen Lu
- Zhi Zhang
- Xinjie He
- Hyunsik Chae
- Ethan Ji
- Alexander K Taylor
- Vigyan Sahai
- Yiwen Kou
- Kai-Wei Chang
- Raghu Meka
- Nanyun Peng
- Amit Sahai
- Terence Tao
- Wei Wang
status: claimed
claim: disproved
scope: partial
published: 2026-10-02
submitted: null
links:
- url: https://arxiv.org/abs/2610.02945v1
  kind: preprint
  date: 2026-10-02
- url: https://github.com/uclanlp/continual-graph-memory/blob/23367c6568c344d9c4dbf59be3f39b39f5d54324/results/erdos_811.pdf
  kind: preprint
- url: https://arxiv.org/abs/2610.02945v2
  kind: preprint
  date: 2026-11-06
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** For every $q\ge4$ and $m=\binom q2$, Zhang et al. report
balanced $m$-colorings of arbitrarily large $K_n$, $n\equiv1\pmod m$,
without a rainbow $K_q$. They credit the constructions to Ansatz.

**Covers.** This would exclude the same cliques as
[[problems/ramsey_theory/E0811/claims/2026_09_15_kitamura|Kitamura's claim]].
It leaves noncomplete graphs in
[[problems/ramsey_theory/E0811/_index|Problem 811]] unclassified.

**Depends on.** The
[[../library/ramsey_theory/zhang_et_al_2026_balanced_edge_colourings_no_rainbow_clique/theorem_1_1|report's Theorem 1.1]]
uses lexicographic powers of an avoiding coloring for each $q$.

**Dating.** Appendix B of the first arXiv version, submitted 2 October
2026, states the result. Its byline supplies the authors here. The report
is dated 25 September and its repository commit 26 September. Neither
establishes when the repository became public.

**Standing.** Claimed. The report describes checks by GPT-6 Astra and a
separate language model. The proof and the computer checks have not been
verified here.
