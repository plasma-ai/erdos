---
name: problems/integer_sequences/E0770/claims/2026_11_21_mackenzie
title: MacKenzie's preprint, the third question through prime primitive roots
desc: |
  Dillon MacKenzie's preprint, posted to Zenodo on 21 November 2026, claims
  the third question for every fixed $\epsilon>0$ from a bound for the least
  prime primitive root under GRH for Dirichlet $L$-functions, which it says
  Alpöge's proof supplies, and credits Korsky with the implication under
  GRH. A Lean file states the arithmetic reduction. The claim is pending.
authors:
- Dillon MacKenzie
status: claimed
claim: proved
scope: partial
published: 2026-11-21
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.24409350
  kind: preprint
  date: 2026-11-21
- url: https://github.com/dmack6/erdos-770-lean/blob/8396699efb7de84a18e915e66d1cdf03a1915e8c/Erdos770.lean
  kind: formalization
  date: 2026-11-21
- url: https://github.com/dmack6/erdos-770-iii-lean/blob/12ee659b9c8a600d04c1a157aaebb1a0401794a3/Erdos770.lean
  kind: formalization
  date: 2026-11-25
created: 2026-11-25T21:10:00Z
updated: 2026-11-25T21:10:00Z
---

***

**Claim.** With $h(n)$ and $P(n)$ as in the Formulation of
[[problems/integer_sequences/E0770/_index|Problem 770]], Dillon MacKenzie's
preprint *The large-prime threshold in Erdős Problem 770(iii)* states as its
Theorem 1 that for every $\epsilon>0$ there is $N_\epsilon$ such that every
$n\ge N_\epsilon$ with $P(n)>n^\epsilon$ has $h(n)=P(n)$. It defines $h(n)$
as the least $m\ge2$ for which $\gcd(a^n-1:2\le a\le m)=1$, which agrees
with the Formulation. Its Lemma 2 states that for each $\delta>0$ every
sufficiently large prime $r$ has a prime primitive root below $r^\delta$. It
takes this from Theorem 2 of McGown, Treviño and Trudgian (Funct. Approx.
Comment. Math. 55 (2016)), a bound for the least prime primitive root modulo
a prime $r\ge10^9$ under the generalized Riemann hypothesis for Dirichlet
$L$-functions, and says that this hypothesis "is supplied by Alpöge's
proof", citing Alpöge's announcement of 20 November 2026 and Sutherland's
report of independent verification of its Dirichlet $L$-function statements.
The proof takes a prime $r$ dividing $a^n-1$ for every $2\le a\le P(n)$, so
$r>P(n)$ and $r-1\nmid n$. When $r\le n^2$, a prime primitive root
$q<r^{\epsilon/2}\le n^\epsilon<P(n)$ would satisfy $q^n\equiv1\pmod r$ and
force $r-1\mid n$. When $r>n^2$, for a fixed $k>\max\{2/\epsilon,1\}$ the
products of $k$ distinct primes up to $n^{2/k}$ are at most $n^2<r$, lie
among the roots of $X^n-1$ in $\mathbf F_r$, and by the prime number theorem
number more than $n$. Fermat's little theorem gives $h(n)\ge P(n)$. The
preprint states no bound of $h(n)$ by a power of $\log n$.

**Formalization.** The repository dmack6/erdos-770-lean, whose README calls
it the Lean 4 formalization of the arithmetic reduction in the preprint,
holds one file, `Erdos770.lean`, which imports only core Lean; its toolchain
file pins Lean 4.19.0. Its theorem `Erdos770Reduction.threshold` concerns
one positive integer $n$ and a prime $p$ with $p-1\mid n$ and every prime
$r$ with $r-1\mid n$ at most $p$, and concludes that $p$ is the first cutoff
at which the gcd of the $a^n-1$ is $1$. It takes four hypotheses: Fermat's
congruence $a^{p-1}\equiv1\pmod p$ for $2\le a<p$; for every prime $r$ with
$p<r\le n^2$, some $q$ with $2\le q\le p$ whose powers are $1$ modulo $r$
exactly at the multiples of $r-1$; more than $n$ distinct products of
factors between $2$ and $p$, each at most $n^2$; and the bound that $X^n-1$
has at most $n$ distinct roots modulo a prime. The README says that these
inputs are explicit hypotheses in Lean and that the preprint gives the
argument from the generalized Riemann hypothesis to the eventual statement,
and reports that the file prints the axioms `propext`, `Classical.choice`
and `Quot.sound` for the theorem. The file proves neither Lemma 2 nor the
count, and states nothing for all large $n$. A second repository,
dmack6/erdos-770-iii-lean, created on 25 November 2026, holds a copy of the
same Lean file and toolchain, with a README that lists the four inputs.
Neither was built here.

**Credit.** The preprint says that "Korsky previously recorded the
implication under GRH in his notes on Erdős Problem 769", citing the notes
of his 5 August 2026 proof-claim post
([[problems/integer_sequences/E0770/claims/2026_08_05_korsky|his claim page]]),
and the second repository's README names "Samuel Korsky's earlier GRH
implication". The preprint cites McGown, Treviño and Trudgian for the
primitive-root bound and Alpöge and Sutherland for the hypothesis. Its
acknowledgment says that OpenAI Codex assisted with developing and writing
the exposition.

**Covers.** The third question of the modified Statement, for every fixed
$\epsilon>0$. Korsky's claim covers the same question under the same
hypothesis from 5 August 2026, by the subgroup and product-counting
argument; the preprint replaces the prime outside a proper subgroup by a
prime primitive root for the primes $r\le n^2$. Not covered: the densities
$\delta_p$ of the first question and $\liminf h(n)$ of the second.

**Dating.** The Zenodo record (its API record, read on 2026-11-25) gives the
publication date 21 November 2026 and was created at 01:12 UTC that day;
the preprint itself prints the date 20 November 2026. GitHub's records of
the first repository, read on 2026-11-25, give its creation at 04:26 UTC on
21 November 2026 and, in its event list, which keeps the last 30 days, the
creation of its default branch at 04:27 UTC that day; its one commit has the
same date. The second repository was created at 16:49 UTC on 25 November
2026.

**Standing.** Claimed. The preprint is unrefereed and its proof was not
checked here; the Lean file was not built here, and it formalizes only the
arithmetic step from its four hypotheses. The generalized Riemann hypothesis
for Dirichlet $L$-functions is contained in
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]],
which the library accepts; McGown, Treviño and Trudgian's theorem is not
held in this library and was not read here.

**Depends on.** Theorem 2 of McGown, Treviño and Trudgian, not held in this
library, under the generalized Riemann hypothesis for Dirichlet
$L$-functions, which
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]
supplies. Nothing in this wiki.
