---
name: problems/extremal_graph_theory/E0713/claims/2026_12_15_kang_wang_zhao
title: Kang, Wang and Zhao's counterexamples to the Turán asymptotic
desc: |
  Kang, Wang and Zhao claim that a single forbidden bipartite graph can
  have extremal number of order $n^{3/2}$ with no asymptotic coefficient.
authors:
- Liying Kang
- Yuanpei Wang
- Xiamiao Zhao
status: claimed
claim: disproved
scope: partial
settles:
- asymptotic
published: 2026-12-15
submitted: null
links:
- url: https://arxiv.org/abs/2612.24129v1
  kind: preprint
  date: 2026-12-15
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** For every fixed even $\ell\ge58$, Kang, Wang and Zhao claim
that the bipartite graph $H_\ell$ with $7\ell+1$ vertices and $12\ell$
edges constructed on p. 2 has $\operatorname{ex}(n,H_\ell)=\Theta(n^{3/2})$,
but the ratio to $n^{3/2}$ has distinct lower and upper limits. No other
power could yield a finite positive limit.

**Covers.** Each example would disprove the first question of the modified
Statement of [[problems/extremal_graph_theory/E0713/_index|Problem 713]].
The second asks about rationality where a power asymptotic exists.
It remains open.

**Depends on.**
[[../library/extremal_graph_theory/kang_wang_zhao_2026_bipartite_turan_numbers_without_asymptotic_leading_coefficients/theorem_1_2|Theorem 1.2]]
(p. 3), read for its statement and proof outline. The paper invokes
lemmas from Wang and Zhao [12] in the argument restricting near-extremal
orders. Those lemmas were not checked here.

**Dating.** The first arXiv version was submitted on 15 December 2026
at 09:55 UTC. The
[[problems/extremal_graph_theory/E0713/claims/2026_12_10_gpt_6_2_astra|GPT-6.2 Astra submission]]
was public on 10 December.

**Standing.** Claimed. The authors report using generative AI to discuss
strategies, check proofs and improve the exposition (p. 18). The preprint
has no known refereeing and the proof was not verified here.
