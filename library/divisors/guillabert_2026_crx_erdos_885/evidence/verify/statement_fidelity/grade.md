---
name: divisors/guillabert_2026_crx_erdos_885/evidence/verify/statement_fidelity/grade
title: "Problem 885 — Grade of the statement review"
desc: |
  Grade for Problem 885. The review addresses the full question as stated.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T01:01:36Z
---

# Problem 885 — Grade of the statement review

***

**PASS** — The **refutation-failed** verdict in `report.md` is supported.
`Erdos885.not_erdos_885` states the full negative answer on the domain of
the problem. It agrees with the result statement and the claim.

## Subject and independence

Graded 2026-12-22 00:52:40 UTC. The statement was frozen on 2026-12-22 at
00:48 UTC and the report dates its examination to 00:49 UTC. The independent
mathematical reviewer (GPT-6) records a fresh context, no part in authorship,
the unchanged inputs and no excluded exposure. The independent mathematical
grader (GPT-6) worked in a separate fresh context and had no part in the
subject or the report.

The allowed and actual reading for grading comprised `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 212, 324
and 885. The reviewer records only the first three for each. This judgment
uses `Erdos885.factorDifferenceSet` and `Erdos885.not_erdos_885` in
`Challenge.lean`, the problem, claim and result extracts in `subject.md`,
and their comparison in `report.md`. No other report supplies a premise.
No proof, replay result, prior grade, outside search or author discussion
entered the assessment.

## Independent checks

The natural size $k$ is constrained by $k\ge1$. Classical negation of the
whole assertion gives some such $k$ for which every set of exactly $k$
positive integers has fewer than $k$ common differences. The negation
specifies no failing size. The singleton $\{1\}$ succeeds at size one.
At size two, $16$ and $100$ each give zero by equal factors and $15$ by
the pairs $(1,16)$ and $(5,20)$ respectively. A reading excluding success
at every size would therefore be false.

The problem defines $D$ only for positive products. Sorting the members of
a valid `Finset` gives the strictly increasing list in the question, and
taking the set of the list entries reverses the correspondence. The bounded
intersection requires each selected product to realize the same difference
$d$, with fresh factors allowed for each product and each $d$. Integer
subtraction precedes the absolute value. Thus $D(6)=\{1,5\}$, with neither
a spurious zero from truncated subtraction nor a second count for reversing
factors. Negative integer factor pairs for positive products would add
nothing, since simultaneous sign reversal preserves absolute difference.

The strongest potential defect is that `Set.ncard` vanishes on infinite
sets. In particular $D(0)$ would contain every natural number. But a valid
set $S$ is nonempty and has a positive minimum $m$. For $ab=m$ both factors
lie between $1$ and $m$, so the common intersection lies in
$\{0,\ldots,m-1\}$. This rules out both an empty indexing family and any
infinite intersection. The cardinality is the ordinary number of distinct
differences. Equality at $k$ suffices for success before negation.

## Limits

The report meets the statement-review requirements of `verification.md`.
Only elementary arithmetic, classical logic and standard set conventions
are needed. The examples check the interpretation and do not prove the
negative answer. No external theorem or computation requires verification.
The grade covers neither a proof nor correspondence with a separate
solution or conjecture file. It confers no tier.
