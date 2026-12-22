---
name: problems/factorials_binomials/E0396/claims/2025_02_25_alekseyev
title: Alekseyev's witnesses for k = 6 and 7
desc: |
  Max Alekseyev's terms $a(6)=7979090$ and $a(7)=101130029$ of the OEIS entry
  A375077 are the least $n$ with $n(n-1)\cdots(n-k)\mid\binom{2n}{n}$ for $k=6$
  and $k=7$. So those two instances have the answer yes. Ulas printed the same
  values in 2013, so the terms add nothing to his table.
authors:
- Max Alekseyev
status: accepted
claim: proved
scope: partial
evidence:
- reviewed
published: 2025-02-25
submitted: null
links:
- url: https://oeis.org/A375077
  kind: record
  date: 2025-02-25
created: 2026-10-07T19:40:10Z
updated: 2026-12-22T06:44:10Z
---

***

**Claim.** For $k=6$ and $k=7$ there is an $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ are $7979090$ and $101130029$, the terms $a(6)$ and $a(7)$ of the
OEIS entry A375077, which its extension line credits to Max Alekseyev on
25 February 2025. They are, digit for digit, the least values that Ulas
printed for $k=6$ and $k=7$ in Table 4 of his 2013 paper
([[problems/factorials_binomials/E0396/claims/2013_01_25_ulas|Ulas's page]]),
so the terms add no value to that table. A witness is checked through
Kummer's theorem, as
[[problems/factorials_binomials/E0396/claims/2024_07_29_stephan|Stephan's page]]
explains.

**Covers.** The instances $k=6$ and $k=7$ of the question, each with the
answer yes by an explicit witness. Ulas's table of 2013 settled both
instances with the same witnesses, so this page adds nothing to it.

**Depends on.** No page of this wiki.

**Acceptance.** Plasma AI accepted the witnesses and their minimality
on 22 December 2026. In section III of the
[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/report|independent review]],
the mathematical reviewer (GPT-6) found **refutation-failed**. A
distinct grader (GPT-6) gave
[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/grade|PASS]].
Both worked in fresh contexts. They checked the unchanged Claim
excerpt against Plasma AI's
[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/_index|finite calculation]]
and reproduced the result by a reverse search using digit sums.

The reverse scan excluded $7979083$ and $101130021$ smaller positive
blocks respectively. At $k=7$, $n=58068877$ illustrates why the
calculation tests the whole product. Each factor divides separately,
but the product requires four factors of $5$ and only three are
available.
