---
name: arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144
title: Erdos.Problem1144.erdos1144
desc: |
  Høystad proves that for independent fair signs on the primes extended
  by complete multiplicativity, $S(M)/\sqrt M$ almost surely exceeds
  every real threshold at arbitrarily large cutoffs.
created: 2026-12-22T05:09:35Z
updated: 2026-12-22T05:16:50Z
---

***

**Statement.** Choose $f(p)$ independently for each prime $p$, with
probability $1/2$ each for $1$ and $-1$. Extend $f$ to the positive
integers by $f(1)=1$ and $f(ab)=f(a)f(b)$ for all positive integers
$a,b$. For $M\ge1$ an integer, put $S(M)=\sum_{m=1}^{M}f(m)$. Then
with probability one,

$$
\limsup_{M\to\infty}\frac{S(M)}{\sqrt M}=+\infty.
$$

**Definitions in Lean.** In `Erdos/Problem1144/Model.lean`, `Omega` is
the space of Boolean sequences indexed by $\mathbb N$ starting at zero.
The law `mu` is the product of the fair Boolean law `coin` over all
coordinates. The sign `eps` at $p$ is $1$ for true and $-1$ for false.
For $m\ge1$, `sfKernel` selects the primes whose exponents in $m$ are
odd. The value $f_\omega(m)$ is the product of the signs at those
primes, with the empty product equal to $1$.

In `Statistics.lean`, `S` sums $f_\omega(m)$ over $1\le m\le M$.
In `Targets.lean`, `normSum` at $N$ is
$S_\omega(N+1)/\sqrt{N+1}$. The proposition `Erdos1144` in that file
states that for `mu`-almost every $\omega$, for every real $A$ and
every $N_0\in\mathbb N$, there is an $N\in\mathbb N$ with $N\ge N_0$ and

$$
A\le\frac{S_\omega(N+1)}{\sqrt{N+1}}.
$$

The declaration `Erdos.Problem1144.erdos1144` in `Final.lean`, line 266,
has type `Erdos1144`.

**Source.** In
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/_index|Høystad's Lean development]],
version 1.0.0, the files above are under `Erdos/Problem1144/`.
[`Targets.lean`, lines 39–40](https://github.com/saasom/Erdos1144/blob/a0050daf4bf4992355b5ab189ee9c75cd44795a3/Erdos/Problem1144/Targets.lean#L39-L40)
places all real thresholds inside the same almost-everywhere statement.
The shift $M=N+1$ runs through every positive integer.

**Proof pointer.** [`Final.lean`, lines 266–271](https://github.com/saasom/Erdos1144/blob/a0050daf4bf4992355b5ab189ee9c75cd44795a3/Erdos/Problem1144/Final.lean#L266-L271)
uses two declarations. In
[`HarperCandidateFinalCertificate.lean`, lines 9–19](https://github.com/saasom/Erdos1144/blob/a0050daf4bf4992355b5ab189ee9c75cd44795a3/Erdos/Problem1144/HarperCandidateFinalCertificate.lean#L9-L19),
`candidate_scheduledGaussianRobustCrossing_certificate` supplies a
positive $p$ and a Gaussian crossing estimate for
$(\alpha,\beta,\kappa,\rho)=(7/6,5/4,18,1/2)$. The final step applies
`erdos1144_of_candidateScheduledGaussianRobustCrossing` in
[`HarperCandidateGaussianAssembly.lean`, lines 124–130](https://github.com/saasom/Erdos1144/blob/a0050daf4bf4992355b5ab189ee9c75cd44795a3/Erdos/Problem1144/HarperCandidateGaussianAssembly.lean#L124-L130)
to this estimate and the inequalities on the parameters.

**Read status.** Proof verified for `Erdos.Problem1144.erdos1144`.
On 22 December 2026 the
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/replay_receipt|kernel replay]]
checked the proof against the standalone statement. The
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/statement_fidelity/grade|graded statement review]]
covered the definitions and the full one-sided limsup assertion.
The theorem gives no rate of growth and makes no assertion about
negative excursions or the weighted sums $\sum_{m\le M}f(m)/\sqrt m$.

**Bears on.** This is
[[../wiki/problems/arithmetic_functions/E1144/claims/2026_09_06_hoystad|Høystad's claim]]
for [[../wiki/problems/arithmetic_functions/E1144/_index|Problem 1144]].
