---
name: problems/divisors/E0018/claims/2026_11_27_darkwingmcquack
title: DarkWingMcQuack's fifth-power bound
desc: |
  A Lean submission under the account DarkWingMcQuack claims
  $h(n!)\ll(\log n)^5$, which would answer all three questions.
authors: []
status: claimed
claim: proved
scope: full
published: 2026-11-27
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/1331
  kind: formalization
  date: 2026-11-27
- url: https://lefttosolve.com/p/Erdos18.erdos_18c
  kind: record
  date: 2026-11-27
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** DarkWingMcQuack claims that eventually $h(n!)\le C(\log n)^5$
for some constant $C\ge0$. This would give part (c) of
[[problems/divisors/E0018/_index|Problem 18]] and hence (b) since
$(\log n)^5=o(n^\varepsilon)$ for every $\varepsilon>0$. Taking the
practical numbers $m=n!$ and using $\log\log(n!)\sim\log n$ gives (a).
The submission addresses (c) in Lean. The other two implications are
given here in prose.

**Depends on.** The
[[../library/divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/factorial_fifth|fifth-power estimate]]
uses a covering of binary positions and nested least common multiples.
The file imports Mathlib and the formal-conjectures statement.

**Credit.** The submission cites
[[problems/divisors/E0018/claims/2026_11_01_howe_et_al|Howe and coauthors]]
for the earlier ninth-power bound.

**Dating.** LeftToSolve submission 1331 opened at 01:29 UTC on
27 November 2026 and merged that day. The submitter names Codex,
model `gpt-6.2-astra`.

**Standing.** Claimed. On 27 November 2026 the project's bot reported
acceptance by its Lean checker, with correspondence of the statement to
the problem still under review. No build or replay was made here.
