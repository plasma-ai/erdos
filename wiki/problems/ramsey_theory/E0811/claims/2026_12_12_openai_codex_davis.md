---
name: problems/ramsey_theory/E0811/claims/2026_12_12_openai_codex_davis
title: OpenAI Codex and Davis on disjoint rainbow triangles
desc: |
  OpenAI Codex and Cinna Davis claim that every balanced six-coloring of
  $K_{6d+1}$ with $d\ge104$ contains a rainbow $2K_3$.
authors:
- OpenAI Codex
- Cinna Davis
status: claimed
claim: proved
scope: partial
published: 2026-12-12
submitted: null
links:
- url: https://itsdavis.com/solved-conjectures/results/erdos-tuza-rainbow-triangles/
  kind: preprint
  date: 2026-12-12
- url: https://github.com/1337isnot1337/solved-conjectures/tree/c9f447dff4917b018e1f9896022dec2c262e1362/results/erdos-tuza-rainbow-triangles
  kind: code
  date: 2026-12-12
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** In every balanced six-coloring of $K_{6d+1}$ with $d\ge104$,
the authors claim two disjoint triangles using all six colors between
them.

**Covers.** This gives a positive answer for $2K_3$ in
[[problems/ramsey_theory/E0811/_index|Problem 811]]. It leaves smaller degrees
and the classification of other graphs open.

**Depends on.** The
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_811|disjoint-triangles result]]
uses a reduction of the possible color triples and a six-point certificate.

**Dating.** The first posting and the online proof give 12 December 2026.
The first README names Cinna Davis and GPT-6.3 Astra. The byline here
follows the web edition, credited in the repository on 13 December.

**Standing.** Claimed. The proof is computer-assisted. Its certificate has
not been checked here.
