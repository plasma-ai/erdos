---
name: problems/factorials_binomials/E0396/claims/2026_03_18_kesarwani
title: Kesarwani's witnesses for k = 8 to 11 and k = 15
desc: |
  OEIS A375077 credits Sharvil Kesarwani with the terms for $k=8$ to
  $11$ and $k=15$. All five witnesses have been checked. Their
  minimality remains unverified here.
authors:
- Sharvil Kesarwani
status: claimed
claim: proved
scope: partial
published: 2026-03-18
submitted: null
links:
- url: https://oeis.org/A375077
  kind: record
  date: 2026-03-18
- url: https://www.erdosproblems.com/forum/thread/396
  kind: discussion
  date: 2026-03-25
created: 2026-10-07T19:40:10Z
updated: 2026-12-22T06:44:10Z
---

***

**Claim.** For $k=8,9,10,11$ and $k=15$ there is an $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ are

$$
339949252,\quad 1019547844,\quad 17609764994,\quad 1070858041585
$$

for $k=8,\ldots,11$ and $2394789405254721$ for $k=15$. They are the terms
$a(8)$ to $a(11)$ and $a(15)$ of the OEIS entry A375077, whose extension
lines credit them to Sharvil Kesarwani on 18 March 2026 and 14 July 2026.
The terms for $k=8$ and $k=9$ are, digit for digit, the least values that
Ulas printed in Table 4 of his 2013 paper
([[problems/factorials_binomials/E0396/claims/2013_01_25_ulas|Ulas's page]]);
what Kesarwani adds to that table is the terms for $k=10$, $11$ and $15$.
Kesarwani's posts in the erdosproblems.com discussion thread, from 25 March 2026
on, describe the optimizations of their search program, which a third party ran
to find the $k=14$ term recorded on
[[problems/factorials_binomials/E0396/claims/2026_04_03_dehorty_kesarwani|the joint page]].
A witness is checked through Kummer's theorem, as
[[problems/factorials_binomials/E0396/claims/2024_07_29_stephan|Stephan's page]]
explains. The separate report of minimality for $a(8)$ to $a(13)$
is discussed on
[[problems/factorials_binomials/E0396/claims/2026_03_23_dehorty|Dehorty's page]].

**Covers.** The instances $k=8,9,10,11$ and $k=15$ of the question, each
with the answer yes by an explicit witness. Ulas's table of 2013 settled
$k=8$ and $k=9$ with the same witnesses; the instances this page adds are
$k=10$, $11$ and $15$.

**Depends on.** No page of this wiki.

**Standing.** Claimed. Plasma AI verified divisibility for these witnesses
on 22 December 2026. In section IV of the
[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/report|independent review]],
the mathematical reviewer (GPT-6) found **refutation-failed** for
divisibility alone. A distinct grader (GPT-6) gave
[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/grade|PASS]]
for that scope. Both worked in fresh contexts and checked the full
product at each listed endpoint in the unchanged Claim excerpt.

The check includes the July extension at $k=15$. For $k=8,9,10$
the blocks require respectively $12,12,15$ factors of $2$, using
every available factor in each case. The review did not assess
Dehorty's search or establish any of these five minima.
