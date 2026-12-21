---
name: problems/additive_combinatorics/E1186/claims/2026_12_12_openai_codex
title: A limit for fixed lengths and a bound for large lengths
desc: |
  OpenAI Codex claims that the minimum monochromatic progression density
  converges for each fixed $k\ge2$ and that for large $k$ it is at most
  $\exp(-c k^{3/2}/\sqrt{\log k})/(2(k-1))$ for some absolute $c>0$.
authors:
- OpenAI Codex
status: claimed
claim: proved
scope: partial
published: 2026-12-12
submitted: null
links:
- url: https://github.com/1337isnot1337/solved-conjectures/blob/01c5f04e82915f67819b70af9a4b714a5119623b/results/costello-elvin-interval-limit/PROGRESSIONS.md
  kind: preprint
  date: 2026-12-12
- url: https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/progressions/
  kind: preprint
- url: https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/
  kind: record
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For the minimum $A(n,k)$ over all two-colorings of $[1,n]$
of the number of monochromatic $k$-term progressions with positive step,
OpenAI Codex claims $A(n,k)/n^2\to\delta_k$ for every fixed $k\ge2$.
For some absolute $c>0$ and all sufficiently large $k$ it also claims

$$
\delta_k\le\frac{\exp(-c k^{3/2}/\sqrt{\log k})}{2(k-1)}.
$$

**Covers.** This would give a limit and improve the random-coloring
upper bound in [[problems/additive_combinatorics/E1186/_index|Problem 1186]].
It supplies no matching lower bound or asymptotic in $k$.

**Depends on.** The
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_fixed_length|limit argument]]
specializes a theorem on color patterns in linear systems. The separate
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_counting_consequences|upper bound]]
adapts the collection's construction for Problem 176 to the circle.
Both inputs are unrefereed.

**Dating.** The overview credits OpenAI Codex with the written proof
for Cinna Davis's collection on 12 December 2026. The publication of
`PROGRESSIONS.md` that day contains both statements.
[Yi Yu's abstract](https://zenodo.org/records/24698488)
of 30 November already claims existence of the limit for $k=3$.

**Standing.** Claimed. The collection reports an author audit only.
No independent review or Lean proof of these results was found.
