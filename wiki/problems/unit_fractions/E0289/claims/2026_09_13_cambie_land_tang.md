---
name: problems/unit_fractions/E0289/claims/2026_09_13_cambie_land_tang
title: Cambie, Land and Tang on separated intervals of size two to four
desc: |
  For every sufficiently large $k$, one can choose exactly $k$
  separated intervals with reciprocal sum one. All have size two
  except for members of a fixed finite set of triples and quadruples.
authors:
- Stijn Cambie
- Johan Land
- Yuren Tang
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-09-13
submitted: null
links:
- url: https://github.com/beetree/math_erdos_289/blob/v2.0-clt-certificate/erdos_289_CLT_proof.pdf
  kind: preprint
  date: 2026-09-13
- url: https://doi.org/10.5281/zenodo.22731916
  kind: record
  date: 2026-09-13
- url: https://github.com/beetree/math_erdos_289/tree/v2.0-clt-certificate/Erdos289CLT
  kind: formalization
  date: 2026-09-13
- url: https://github.com/beetree/math_erdos_289/pull/2
  kind: discussion
  date: 2026-09-13
created: 2026-12-22T04:23:11Z
updated: 2026-12-22T04:23:11Z
---

***

**Claim.** Stijn Cambie, Johan Land and Yuren Tang prove that there
are a finite set $S$ of integer intervals and a threshold $k_0$ such
that for each integer $k\ge k_0$ one can choose $k$ integer intervals
$I_i=[a_i,b_i]$ with $a_1\ge2$, $a_{i+1}\ge b_i+2$ for $i<k$ and
$\sum_{i=1}^k\sum_{n\in I_i}1/n=1$. Each $I_i$ has two, three or four
elements and each with more than two belongs to $S$. The missing
integer between successive intervals gives both disjointness and
non-adjacency. This answers the full
[[problems/unit_fractions/E0289/_index|Problem 289]].

**Dating.** The joint manuscript *Separated intervals with reciprocal
sum one* appears in the public
[pull request](https://github.com/beetree/math_erdos_289/pull/2) opened
on 13 September 2026 UTC. The first joint revision, release
`v2.0-clt-certificate` and [Zenodo deposit](https://doi.org/10.5281/zenodo.22731916)
are all dated that day in UTC. The TeX author field, the release's
`CITATION.cff` and the deposit name the three authors in this order.
The declaration on p. 4 credits GPT-6 with simplifying the earlier
arguments of Land and Tang, references [4] and [5].

**Earlier claims.** The individual postings of
[[problems/unit_fractions/E0289/claims/2026_09_04_land|Land]] and
[[problems/unit_fractions/E0289/claims/2026_09_07_tang|Tang]]
precede the joint paper. Tang reports completing the manuscript in
August. Both individual statements allow only sizes two and three.
Land also requires containment in $[1,20k]$. The joint theorem
gives neither guarantee. The date and review here apply only to the
joint result.

**Depends on.** The written proof is
[[../library/unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/theorem_1|Theorem 1]]
in the tagged edition. The review obtains the prime estimate in §2
from Dusart's Theorem 6.9 (6.5) and checks the finite matching in §4
against Hall's Theorem 1, both linked on the result page.
Both external statements and their applications were checked. Their
proofs and the citation to Hardy and Wright were outside the review.

**Acceptance.** Plasma AI accepted the written proof on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) returned
**refutation-failed** in the
[[problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/report|report]].
A separate mathematical grader (GPT-6) gave the review a
[[problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/grade|grade]]
of **PASS**. Both worked in fresh contexts. The review covers the
whole of Theorem 1 and the deduction of the separated formulation.

**Formalization.** The release lists a Lean development in
`Erdos289CLT/` alongside the one for Land's individual result.
The review certifies neither formalization.
