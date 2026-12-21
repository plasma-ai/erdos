---
name: divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii
title: Erdos887.erdos_887.parts.ii
desc: |
  Guillabert claims a single bound for every fixed $C>0$ once $n$ is
  sufficiently large in terms of $C$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** [[divisors/guillabert_2026_crx_erdos_887/_index|Guillabert]],
`Solution.lean`, `Erdos887.erdos_887.parts.ii`.

**Statement.** The theorem asserts that there exists a natural number $K$
such that for every real $C>0$ and all sufficiently large natural numbers
$n$, at most $K$ divisors of $n$ lie strictly between $\lfloor\sqrt n\rfloor$
and $\lceil\sqrt n+Cn^{1/4}\rceil$. For integer divisors these inequalities
are equivalent to the strict real ones.

**Proof pointer.** The file applies `Erdos886Route.main` with OpenAI's
unrefereed `jointRadicalBound` and $\epsilon=1/5$ as in
[[divisors/guillabert_2026_crx_erdos_886/erdos_886|the proof for Problem 886]].
For $n\ge C^{20}$ one has $Cn^{1/4}\le n^{3/10}$, so after also imposing
the threshold of that estimate the same $K$ works.

**Read status.** Claims checked. Read the statement, reduction and the
hypothesis of `Erdos886Route.main` on 2026-12-20. No build or proof
verification.

**Bears on.** The conclusion answers
[[../wiki/problems/divisors/E0887/_index|Problem 887]] without specifying
the least possible $K$.
