---
name: problems/divisors/E0486/claims/evidence/verify/whole_claim
desc: |
  Review of Wang's written counterexample to Problem 486.
created: 2026-12-22T03:33:02Z
updated: 2026-12-22T03:39:02Z
---

# problems/divisors/E0486/claims/evidence/verify/whole_claim

[[problems/divisors/E0486/claims/evidence/verify/_index|..]]

[[problems/divisors/E0486/claims/evidence/verify/whole_claim/grade|grade]]: PASS on 22 December 2026 for the refutation-failed verdict on Wang's
written proof of Theorem 1.1 and the full disproof of Problem 486.

[[problems/divisors/E0486/claims/evidence/verify/whole_claim/report|report]]: The review of 22 December 2026 returned refutation-failed on Theorem 1.1
for one fixed system under strict activation, including both bounds.

***

## Review inputs

The [extracts and source locators](../../assets/whole_claim/subject.md)
identify the contents of the frozen `subject.md`. The contract
`verification.md` is `docs/verification.md` as read on 22 December 2026 UTC.

The subject was frozen at 03:25:06 UTC on 22 December 2026. The
reviewer and grader each worked in a fresh context and disclosed no
exposure to excluded material. The reviewer used extracted PDF text.
The grader read all ten pages. The controlling `proof.pdf` is Wang's
[22 July revision](https://github.com/ShouqiaoW/erdos/blob/1b1acc32a856fa94a598b5c1bb0ae29c8086714d/486/paper.pdf).
The reading text `proof.md` covered Sections 1–5 and the references.
The six images showed the statements cited in the extracts, with two
images for Hoeffding. Neither reader used the
[repository license](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/LICENSE).

The reviewer reported **refutation-failed**. The distinct grader gave
**PASS** without requiring a correction. Theorem 1.1 gives both bounds
for one fixed system under strict activation. The review covers the
written proof only. The problem statement, mathematical claim and
manuscript agree with the frozen subject. The accounts of standing,
dating and source checks and the library result page are outside it.

## Source checks

The six extracts were checked against the cited editions separately
from the review on 22 December 2026 UTC. The copies of the Stanford
notes and Hoeffding's paper were retrieved that day. The logarithmic
density conclusion for sets of multiples agrees with Davenport and Erdős
(1936), pp. 147–149, Theorem 1(a), and their 1951 paper, pp. 19–20,
equations (1)–(3). Including the cutoff $x$ changes the unnormalized
sum by at most $1/x$.

The extract of [Araújo's Theorem 3.25](https://arxiv.org/abs/2602.24031v1)
omits the surrounding conventions. Section 2, p. 5, starts $\mathbb N$
at one. Section 3.1, p. 13, counts residues in the quotient, and §3.2,
p. 24, takes density on $[1,N]$. On p. 26 the proof counts terms of each
progression after omitting its initial representative. Thus for positive
moduli $b_i$ and residue sets $S_i\subseteq\{0,\ldots,b_i-1\}$ the
exclusions $S_i+b_i\mathbb N$ begin with the test at $b_i$. Under
$\sum_i|S_i|/b_i<\infty$ the natural density of the survivors equals
the limit of the densities for finite prefixes. The review gives the
tail estimate directly for both activation rules. This comparison
supplies no premise of Wang's counterexample.

## Filing

The report and grade gained page metadata and a separator below each
title. The subject omits the revision identifier and the instruction
about reading the extracts. The introduction to the two proof files
identifies them as supplied copies. Their names and the six printed
locators replace local links to the copies and images. The extracts
identify the paper, reading text and images without reproducing them.
The mathematical excerpts, checks and verdicts are unchanged.
