---
name: problems/factorials_binomials/E0396/claims/2026_03_18_kesarwani
title: Kesarwani's witnesses for k = 8 to 11 and k = 15
desc: |
  Sharvil Kesarwani's terms $a(8)$ to $a(11)$ and $a(15)$ of the OEIS entry
  A375077 are the least $n$ with $n(n-1)\cdots(n-k)\mid\binom{2n}{n}$ for those
  $k$. So those instances have the answer yes. The terms for $k=8,9$ are the
  values Ulas printed in 2013; those for $k=10$, $11$ and $15$ are new.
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
updated: 2026-12-04T01:55:27Z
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
explains; the minimality of the terms $a(8)$ to $a(13)$ is separately
certified by the exhaustive search recorded on
[[problems/factorials_binomials/E0396/claims/2026_03_23_dehorty|Dehorty's page]].

**Covers.** The instances $k=8,9,10,11$ and $k=15$ of the question, each
with the answer yes by an explicit witness. Ulas's table of 2013 settled
$k=8$ and $k=9$ with the same witnesses; the instances this page adds are
$k=10$, $11$ and $15$.

**Depends on.** No page of this wiki.

**Standing.** The entry is an edited database record, not a refereed
publication, and the erdosproblems.com commentary on a problem it labeled OPEN
points to the entry without accepting a result. The claim stays claimed.
