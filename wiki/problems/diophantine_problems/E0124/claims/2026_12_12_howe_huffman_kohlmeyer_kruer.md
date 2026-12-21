---
name: problems/diophantine_problems/E0124/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on finite deletion
desc: |
  The authors claim that for bases with gcd one the corrected reciprocal
  sum condition suffices at every positive cutoff. This would answer the
  second question.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: partial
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
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** For a finite set $D$ of integers at least three with $\gcd D=1$
and $\sum_{d\in D}1/(d-1)\ge1$, Howe, Huffman, Kohlmeyer and Kruer claim
that the subset sums of the powers $d^j$, $d\in D$, $j\ge0$, contain every
sufficiently large integer even after any finite deletion of pairs $(d,j)$.

**Covers.** Deleting all pairs with $j<k$ gives every positive cutoff in
the second question of the modified Statement of
[[problems/diophantine_problems/E0124/_index|Problem 124]]. The first
question drops the gcd condition. The authors' accompanying scope note
credits the cutoff-zero case to Alexeev using Aristotle.

**Depends on.**
[[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1|Theorem 1]]
of the manuscript, checked at statement level. The argument invokes
projection and convolution estimates of Wu, Shmerkin and Corso–Shmerkin.
The authors supply optional finite checks.

**Dating.** The manuscript is dated 12 December 2026. The prize submission
linking it was posted that day at 18:37 UTC. The Conjectures.io record for
Elias gives an earlier verification time on the same day, with no exact
time of first public listing.

**Standing.** Claimed. The manuscript is unrefereed. Neither the proof nor
the finite checks have been independently verified here.
