---
name: diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1
title: Theorem 1 on prime factors of multiplicity one
desc: |
  An claims that every product of at least three consecutive positive
  integers has a prime factor of multiplicity one.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T15:17:49Z
---

***

**Theorem 1.** On p. 1 of
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/_index|An's first manuscript]],
An claims that for all integers $a\ge1$ and $k\ge3$, some prime $p$
satisfies $p\mid B$ and $p^2\nmid B$ for $B=\prod_{i=0}^{k-1}(a+i)$.

**Proof pointer.** The close of Section 4 combines
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|the exclusion through length 12]],
a residue search for $13\le k\le17$ and an estimate for the whole block
for $k\ge18$. The last argument assigns each prime to a term of maximum
valuation. It uses a spectral height comparison to limit the remaining
finite calculations. Section 5 describes the checks.

**External results.** For the long blocks, the last term $X$ can
be assumed greater than $k^2$ by Bertrand's postulate and Sylvester's
theorem. The latter was checked at statement level through
[Brown, pp. 1–2](https://arxiv.org/abs/2303.05395v1). For $2k<X\le k^2$
the prime it supplies exceeds $k$, so it divides only one term and
its square exceeds $X$. Above that range, Theorem 2.1 and Lemma 2.4
of OpenAI's *Absolute spectral height inequalities on the projective
line* give the rational comparison with the mark $[X:1]$. The
[[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/report|spectral review]]
checks stability, the local pivots and the contact cost, including
at zero weights. The review verifies only parts of the proofs of
Theorem 2.1 and Theorem 10.2, the latter used for the triple estimate.

**Read status.** Proof verified on the specified external premises.
The [[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC include all five independent computations.
For lengths 13–17 the residue and center tests cover all starts.
For lengths 18–34 and 35–127 the remaining starts are at most
$2^{32}$ and $2^{18}$ respectively. The endpoint and slope
calculations exclude lengths 128–511, and an analytic bound covers
every $k\ge512$. On those premises this gives a negative answer to
[[../wiki/problems/diophantine_problems/E0137/_index|Problem 137]].
