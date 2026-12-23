---
name: problems/integer_sequences/E0535/claims
desc: The 5 claim pages of Problem 535, one per claimant's result; the problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T21:33:46Z
updated: 2026-12-23T08:04:31Z
---

# problems/integer_sequences/E0535/claims

[[problems/integer_sequences/E0535/_index|..]]

[[problems/integer_sequences/E0535/claims/1964_03_20_erdos|1964_03_20_erdos]]: Erdős's refereed 1964 theorem (Mathematics of Computation) shows that for each
fixed $r$ the largest set of integers up to $N$ with no $r$ of equal pairwise
gcd has size between $N^{c_r/\log\log N}$ and $N^{3/4+\varepsilon}$.

[[problems/integer_sequences/E0535/claims/1970_11_01_abbott_hanson|1970_11_01_abbott_hanson]]: Abbott and Hanson (Bull. London Math. Soc. 1970) improve Erdős's upper bound
for the largest set of integers up to $N$ with no $r$ of equal pairwise gcd to
$N^{1/2+\varepsilon}$, as Erdős's 1973 survey reports it. The paper is
refereed.

[[problems/integer_sequences/E0535/claims/2026_11_25_hughes|2026_11_25_hughes]]: A Lean file of 25 November 2026, listed under the name Lynn Hughes, states
and proves the upper bound Erdős conjectured,
$f_r(N)\le N^{c/\log\log N}$ for large $N$, from OpenAI's fixed-base
sunflower theorem. It is the earliest proof of that bound this corpus
records; it is not built here.

[[problems/integer_sequences/E0535/claims/2026_11_26_kitamura|2026_11_26_kitamura]]: A Lean development of 26 November 2026 by Kenta Kitamura states and proves
the conjectured upper bound $f_r(N)\le N^{c/\log\log N}$, its case $r=3$,
and an exponential bound for Erdős's stronger variant, all from OpenAI's
fixed-base sunflower theorem. It is not built here.

[[problems/integer_sequences/E0535/claims/2026_11_30_plasma_ai|2026_11_30_plasma_ai]]: Plasma AI's Lean development proves the conjectured upper bound, the
subject of earlier Lean proof claims by Hughes and Kitamura. The bound
follows from Erdős's 1964 reduction and OpenAI's sunflower theorem.
Plasma AI also proves the limit
$\log f_r(N)\cdot\log\log N/\log N\to\log b_r$, with $b_r$ the optimal
exponential base for families without an $r$-sunflower, and the matching
statements for Erdős's stronger variant.

***
