---
name: problems/diophantine_problems/E0124/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on finite deletion
desc: |
  For any finite set of bases $d\ge3$ with joint gcd one and
  $\sum_d1/(d-1)\ge1$, all sufficiently large integers are sums
  of distinct labeled powers after any fixed finite deletion.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: partial
evidence:
- reviewed
settles:
- positive_cutoff
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-124/blob/aed32fe1e1c16954c178fa384f08855624f92984/paper/Powers.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/Ghuffy1/erdos-124
  kind: code
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5760
  kind: discussion
  date: 2026-12-12
created: 2026-12-20T02:40:53Z
updated: 2026-12-22T05:43:40Z
---

***

**Claim.** For a finite set $D$ of integers at least three with $\gcd D=1$
and $\sum_{d\in D}1/(d-1)\ge1$, Howe, Huffman, Kohlmeyer and Kruer claim
that the subset sums of the powers $d^j$, $d\in D$, $j\ge0$, contain every
sufficiently large integer even after any finite deletion of pairs $(d,j)$.

**Covers.** The second question of the modified Statement of
[[problems/diophantine_problems/E0124/_index|Problem 124]], including reciprocal
equality. Deleting every pair with $j<k$ gives the fixed cutoff
$k\ge1$. Conversely, a cutoff above all deleted exponents suffices
for any finite deletion. The threshold can depend on the bases
and the deletion. Equal powers in different rows remain separate
choices. An unused row takes coefficient zero. The first question
allows a nontrivial common divisor and needs a separate argument.

**Depends on.** The written proof of
[[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1|Theorem 1]],
Sections 1–27 and Appendix A. The review checked the applications
of Corso–Shmerkin, Bugeaud–Mignotte–Siksek, Evertse–Ferretti,
Shmerkin and Wu against their statements. It used the degree and
curve facts as stated in Sections 4.3 and 5.1.

**Credit.** The manuscript credits OpenAI's Codex and GPT models
with contributions to the proof, exceptional cases, calculations,
review and writing. The scope note credits the cutoff-zero case
to Alexeev using Aristotle.

**Dating.** The manuscript is dated 12 December 2026. The prize submission
linking it was posted that day at 18:37 UTC. The Conjectures.io record for
Elias gives an earlier verification time on the same day, with no exact
time of first public listing.

**Acceptance.** Plasma AI accepted the written argument on
22 December 2026 UTC. Part B of the
[[problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/report|independent review]]
returned **refutation-failed** for Theorem 1, finite deletion
and the application. A different mathematical reader gave
part B a [[problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/grade|grade of PASS]].
The reviewer and grader (both GPT-6) worked in separate fresh
contexts. They checked the transfer from positive limiting
densities to actual integer intervals, including the margin
needed to extend those intervals at reciprocal equality. The claim
and the cited edition match the reviewed subject.

**Finite checks.** Both readers ran the reviewer's
[[problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/_index|independent calculation]].
All 41 transfer bounds passed. Of 251,221 choices below the
cost limit, six lists survived, each containing one of the two
exceptional triples. The calculation also checked 312 independent
cases and 33 relation cases in the slice estimates. All five
single changes to the input or expected values triggered
assertion failures. The optional source programs were read only.
The review covers neither the proofs of the cited literature
nor the separate formal submission by Elias.
