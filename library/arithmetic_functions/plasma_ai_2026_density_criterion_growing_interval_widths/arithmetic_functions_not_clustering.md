---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/arithmetic_functions_not_clustering
title: Five arithmetic functions that do not cluster under growing widths
desc: |
  The prime factor counts omega and Omega, Euler's totient, the sum of
  divisors and the number of divisors each admit a growing width, small
  against the function off a set of density zero, with bounded normalized
  counts; stated and proved in the separate Lean formalization.
created: 2026-12-02T23:15:00Z
updated: 2026-12-03T00:08:46Z
---

***

## Statement

With hits, admissible widths and clustering as on the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/width_classification|criterion's page]]:
none of the following functions clusters.

1. $\omega(n)$, the number of distinct prime factors of $n$.
2. $\Omega(n)$, the number of prime factors of $n$ counted with multiplicity.
3. $\phi(n)$, Euler's totient.
4. $\sigma(n)$, the sum of the positive divisors of $n$.
5. $\tau(n)$, the number of positive divisors of $n$.

Unfolded, each statement says: there are a width $F$ admissible for $f$ and
natural numbers $C$ and $N$ such that $Q_f(x,F(x))\le C\,F(x)$ for every real
$x\ge N$. So $F(x)\to\infty$, $F(u)/f(u)\to0$ along the integers outside one
set of natural density zero, and the normalized counts stay bounded at every
large real start.

**Source.** The separate formalization identified on the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/_index|source card]]:
`Solution.lean` exports `Erdos122.omega_not_clustering`,
`Erdos122.big_omega_not_clustering`, `Erdos122.totient_not_clustering`,
`Erdos122.sigma_not_clustering` and `Erdos122.tau_not_clustering`, each of the
form `¬ Clustering f`. `Challenge.lean` writes the five functions with
Mathlib's `Nat.primeFactors`, `ArithmeticFunction.cardFactors`, `Nat.totient`,
`ArithmeticFunction.sigma 1` and `Nat.divisors`, cast to the reals. The
source's README says that the widths it builds are at least of the order of
the start at the exceptional starts where they are widened.

**Proof pointer.** For $\omega$: a variance bound
$\sum_{n\le X}(\omega(n)-A(X))^2\le3XA(X)$, with $A(X)$ the sum of the
reciprocals of the primes up to $X$, a width of order $A(X)^{3/4}$ on dyadic
blocks, and wider windows at the starts whose windows hold too many deviant
inputs (`Erdos122/OmegaMoments.lean`, `OmegaEstimates.lean`, `OmegaCounts.lean`,
`Omega.lean`). This is the construction of this corpus's claim
[[../wiki/theory/number_theory/L34_exceptional_widths_for_omega/_index|L34]],
as the source says. For $\Omega$: a second moment of $\Omega-\omega$ and the
same argument (`BigOmegaMoments.lean`). For $\phi$ and $\sigma$: a general
theorem that a nonnegative $f$ fails to cluster when $f(n)/n$ has periodic
approximations of small mean error and few values near zero
(`RatioApprox.lean`, `PeriodicApprox.lean`, `LinearCounts.lean`), applied
through truncations of the prime product and of the divisor expansion
(`TotientApprox.lean`, `SigmaApprox.lean`). For $\tau$: a split of $n$ into its
powerful part and a squarefree cofactor, a Fourier majorant, and the short
exponential-sum bound of Matomäki, Radziwiłł and Tao on the high frequencies,
from the vendored OpenAI formalization (`Erdos122/Tau/`, `Tau.lean`). Sections
5, 6 and 9 to 11 of the project's `blueprint/proof.md` give the prose proofs.

**Read depth.** Claims checked: the five target statements were read clause by
clause in `Challenge.lean` on 2026-12-02 against the Statement above. The proofs
were not read line by line. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-03. Together they support acceptance of
this external result, with no numerical tier.

**Bears on.**

- [[../wiki/problems/arithmetic_functions/E0122/_index|Problem 122]]: under
  the modified Statement, read with real locations and one exceptional set of
  density zero, the property fails for $\omega$, $\Omega$, $\phi$, $\sigma$
  and $\tau$. Erdős reported a proof of the property for $\tau$ and $\omega$
  under a width convention of his own, and expected failure for $\phi$ and
  $\sigma$; the source says that one admissible width with bounded ratios is
  compatible with the intervals he reported, which it does not address.
