---
name: unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one
desc: |
  Cambie, Land and Tang construct any sufficiently large number of
  separated integer intervals with reciprocal sum one. The intervals
  have size two, three or four and all those longer than two come
  from one finite set.
license: Apache-2.0
created: 2026-12-22T04:23:11Z
updated: 2026-12-22T04:33:25Z
---

# unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one

[[unit_fractions/_index|..]]

[[unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/theorem_1|theorem_1]]: Every sufficiently large $k$ admits exactly $k$ separated blocks
with reciprocal sum one, each a pair or one of a fixed finite set
of intervals of size three or four.

***

Stijn Cambie, Johan Land and Yuren Tang, *Separated intervals with
reciprocal sum one*, four-page manuscript in *Erdős Problem 289:
Lean formalizations*, [Zenodo](https://doi.org/10.5281/zenodo.22731916),
release `v2.0-clt-certificate`, 13 September 2026.

**Edition.** Page numbers refer to the root
[PDF](https://github.com/beetree/math_erdos_289/blob/v2.0-clt-certificate/erdos_289_CLT_proof.pdf)
and line numbers to its
[TeX source](https://github.com/beetree/math_erdos_289/blob/v2.0-clt-certificate/erdos_289_CLT_proof.tex).
The PDF prints the title without a byline. Line 15 of the TeX,
`CITATION.cff` and the Zenodo record give the authors in the order
above. The AI declaration on p. 4 (line 293) credits GPT-6 with a
simplification of the arguments of Land [4] and Tang [5]. The
introduction contains an editorial placeholder. The proof ends in
§4 on p. 4. The later text accompanying Land's individual claim adds
a comparison with his earlier result, a formal verification section
and changes to the credits and references.

**Terms.** The Zenodo record and the tagged repository's `LICENSE`
and `CITATION.cff` give Apache-2.0, read on 22 December 2026. The
[deposit](https://zenodo.org/records/22731916) preserves the exact
edition examined. No file of the deposit is held here.

**Digest.** The construction keeps track of a reciprocal sum modulo
one and the number of intervals at the same time. A finite family
supplies every residue in a translate of a finite group at each
of several consecutive counts. As the group grows, adding pairs
of consecutive integers gives overlapping ranges of counts. Their
reciprocal sums stay strictly between zero and two, so residue zero
forces the sum to equal one.

**Read status.** Proof verified for
[[unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/theorem_1|Theorem 1]]
and its implication for the separated formulation in the
[[../wiki/problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/grade|grade]].
The prime bounds and marriage theorem were checked at statement
level. The review excludes the two earlier papers and the Lean code.

**Bears on.** The construction proves the affirmative answer to
[[../wiki/problems/unit_fractions/E0289/_index|Problem 289]].
