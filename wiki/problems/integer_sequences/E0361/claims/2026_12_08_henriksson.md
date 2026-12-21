---
name: problems/integer_sequences/E0361/claims/2026_12_08_henriksson
title: Henriksson's periodic approximation
desc: |
  Adam Henriksson claims a finite recurrence and a variational formula
  giving approximation by greatest common divisors to any fixed accuracy.
authors:
- Adam Henriksson
status: claimed
claim: proved
scope: partial
published: 2026-12-08
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.24966433
  kind: preprint
  date: 2026-12-08
- url: https://github.com/adkn-ox/erdos-number-theory-preprints/blob/219df9cc8dd0cfd1461c825643b48ac1f3aa37dc/erdos-361/Erdos-361-forbidden-subset-sums.pdf
  kind: preprint
  date: 2026-12-08
created: 2026-12-17T10:01:00Z
updated: 2026-12-17T10:01:00Z
---

***

**Claim.** For each fixed $0<c<1$, Theorem 1 of Adam Henriksson's *Forbidden
subset sums and periodic approximation* claims that the maximum in
[[problems/integer_sequences/E0361/_index|Problem 361]] is $D_J(\lfloor
cn\rfloor,n)$ for the recurrence of Section 8 and every integer $J\ge3$. It also
claims $f_c(n)=n\Phi_c(n)+o(n)$ with $\Phi_c$ the supremum of the periodic
functions of Section 2, uniformly approximable by finite maxima.

**Covers.** For each fixed accuracy, the preprint claims that $\gcd(n,Q)$
determines $f_c(n)/n$ to that accuracy for some $Q$ and all sufficiently
large $n$. The recurrence answers the finite optimization by search. The
approximation alone does not give exact counts or an effective choice of $Q$
and threshold.

**Dating.** The [first version](https://doi.org/10.5281/zenodo.24966433) and
[version 1.1](https://github.com/adkn-ox/erdos-number-theory-preprints/blob/219df9cc8dd0cfd1461c825643b48ac1f3aa37dc/erdos-361/Erdos-361-forbidden-subset-sums.pdf)
both date from 8 December 2026. The latter credits GPT-6.2 Astra and calls
for independent review.

**Standing.** The claim is unrefereed. No independent verification is
recorded here.

**Depends on.** Nothing in this wiki.
