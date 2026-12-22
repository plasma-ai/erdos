---
name: problems/integer_sequences/E0985/claims/2015_08_21_mcgown_trevino_trudgian
title: McGown, Treviño and Trudgian's bound gives a smaller prime primitive root
desc: |
  McGown, Treviño and Trudgian's bound gives a smaller prime primitive
  root above 2791, and a direct check covers the remaining odd primes.
  The Dirichlet GRH hypothesis of their bound is a theorem.
authors:
- Kevin McGown
- Enrique Treviño
- Tim Trudgian
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2015-08-21
submitted: null
links:
- url: https://arxiv.org/abs/1508.05182v1
  kind: preprint
  date: 2015-08-21
- url: https://doi.org/10.7169/facm/2016.55.2.5
  kind: paper
created: 2026-11-20T17:51:57Z
updated: 2026-12-22T00:40:59Z
---

***

**Claim.** Every odd prime $p$ has a prime primitive root $q<p$, as asked in
the modified Statement of [[problems/integer_sequences/E0985/_index|Problem 985]].

**Argument.** Theorem 1 of McGown, Treviño and Trudgian,
[*Resolving Grosswald's conjecture on GRH*](https://doi.org/10.7169/facm/2016.55.2.5)
(*Functiones et Approximatio Commentarii Mathematici* 55 (2016), 215–225),
proves that the least prime primitive root modulo $p$ is less than
$\sqrt p-2<p$ for every prime $p>2791$, assuming GRH for Dirichlet
$L$-functions. Their Corollary 2 uses the computation of least prime
primitive roots in Section 4 of Cohen, Oliveira e Silva and Trudgian,
[*On Grosswald's conjecture on primitive roots*](https://doi.org/10.4064/aa8109-12-2015)
(*Acta Arithmetica* 172 (2016), 263–270;
[arXiv:1503.04519v1](https://arxiv.org/abs/1503.04519v1)), which establishes
the bound for $2791<p<2.5\cdot10^{15}$.

For $3\le p\le2791$, the check in
[[problems/integer_sequences/E0985/claims/evidence/_index|evidence/]],
supplied by Plasma AI, enumerates the primes by trial division. A nonzero
residue $q\bmod p$ has order $p-1$ exactly when
$q^{(p-1)/\ell}\not\equiv1\pmod p$ for each prime divisor $\ell$ of $p-1$.
The check finds a prime witness below each of the 405 odd primes in this
range.

**Depends on.** For $p>2791$ the argument takes Theorem 1 of the
2016 paper as an external premise. The library accepts
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|Alpöge's theorem for Dirichlet $L$-functions]].
It places every zero in $0<\operatorname{Re}s<1$ on
$\operatorname{Re}s=1/2$ for every Dirichlet character of every modulus,
primitive or not. This supplies the Dirichlet GRH required by Theorem 1.
The finite check needs no such hypothesis.

**Acceptance.** Plasma AI accepted the written deduction for the modified
Statement on 22 December 2026 UTC. An independent GPT-6 reviewer reported
**refutation-failed** in the
[[problems/integer_sequences/E0985/claims/evidence/verify/whole_claim/report|review]],
and a distinct GPT-6 grader
[[problems/integer_sequences/E0985/claims/evidence/verify/whole_claim/grade|graded the report]] **PASS**.
Both worked in fresh contexts that day. They checked the Claim and
Argument above from the stated Theorem 1 and GRH. Neither checked the
original papers or the large computation cited in them.

The reviewer independently sieved the primes through $2791$. For each
odd prime $p$ the reviewer tried primes $q<p$ in increasing order until
the powers of $q$ covered every nonzero residue modulo $p$. The grader
reran this calculation. Both runs found prime witnesses for all 405 odd
primes. The least witnesses at $p=3$ and $p=2791$ were $2$ and $53$.
Both readers inspected the trial-division and order tests above without
running the supplied program. The original Statement is
**refuted-as-stated** because no prime is smaller than $2$.

**Dating.** The page is named by the day arXiv records for the preprint's
first version, 21 August 2015 (UTC).
