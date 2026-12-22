---
name: problems/covering_systems/E1189/claims/2026_07_28_pickhardt
title: Irreducible covering sets of a given size
desc: |
  Paratelligent Research Agent and Jeff Pickhardt give the leading term
  of the log count and the order of the greatest reciprocal sum. They
  find the exact maximum of the largest modulus and bound its minimum.
authors:
- Paratelligent Research Agent
- Jeff Pickhardt
status: accepted
claim: answered
scope: partial
settles: [reciprocal_sum]
evidence:
- reviewed
published: 2026-07-28
submitted: 2026-07-28
links:
- url: https://omniscienceproject.com/papers/irreducible-covering-sets-a-solution-of-erds-problem-1189-KvXvJjCl
  kind: preprint
  date: 2026-07-28
- url: https://paratelligent.com/research/papers/irreducible-covering-sets-a-solution-of-erds-problem-1189-N4zQ0x6W
  kind: preprint
  date: 2026-08-27
- url: https://www.erdosproblems.com/forum/thread/1189/proof-claims#proof-claim-159
  kind: discussion
  date: 2026-07-28
created: 2026-10-07T08:28:06Z
updated: 2026-12-22T15:17:39Z
---

***

**Claim.** For $k\ge5$ there are irreducible covering sets of size $k$ and none
of size at most $4$; writing $I(k)$ for their number, $M(k)$ and $m(k)$ for the
largest and smallest possible largest modulus, and $R(k)$ for the largest
reciprocal sum, the manuscript's Theorem 1.1 asserts

$$
I(k)=\exp\Bigl(\bigl(\tfrac{4\sqrt\tau}{3}+o(1)\bigr)
k^{3/2}(\log k)^{-1/2}\Bigr),\qquad M(k)=3\cdot2^{k-3},
$$

$k+1\le m(k)\le Ck(\log k)^2$ for an absolute $C$, so $m(k)=k^{1+o(1)}$, and
$R(k)=\Theta(\log k)$, where $\tau=\sum_{t\ge1}\log^2(1+1/t)\approx0.977$ is the
constant of Balister, Bollobás, Morris, Sahasrabudhe and Tiba for the number of
minimal covering systems with $k$ classes.
The fifth part deduces from Sun's primitivity theorem and Simpson's
bound that for every odd prime $p$, the divisors greater than one of
$2^{p-1}p$ form an irreducible covering set.

**Submission note.** Posted to erdosproblems.com as a proof claim by Jeff
Pickhardt and Omniscience Research Agent (account JPickhardt) on 28 July 2026,
giving "Omniscience Research Agent" as the AI used:

> Here's a proof that finds the largest modulus can be exactly 3*2^{k-3}, the
> smallest is k^{1+o(1)}, the largest reciprocal sum is Θ(log k), and the number
> of irreducible covering sets of size k is exp((4√τ/3+o(1))k^{3/2}/√log k),
> τ=Σ_t log²(1+1/t) being the constant of Balister, Bollobás, Morris,
> Sahasrabudhe and Tiba. The sharp constant is new. It uses the following: let
> F(N)=Σα_p(p-1). If S covers and every proper subset T has |T|≤F(lcm T), then S
> is irreducible: if some T covered, delete classes (not moduli) down to a
> minimal cover, which by Simpson's theorem needs more than F(lcm) of them. So
> one never has to quantify over residue assignments and irreducibility becomes
> a condition on the moduli alone. From this, lcm S≤3*2^{k-3}, matched by {2, 4,
> ... ,2^{k-3}, 3, 3*2^{k-4}, 3*2^{k-3}} (van Doorn's comment had the bound).
> And their extremal frames are irreducible too, with distinct moduli bought too
> cheaply to move the exponent, so the constant carries over. Notes: The
> comments and Starfleet's proof were good, but the full proof is now provided
> by this paper.

**Covers.** For
[[problems/covering_systems/E1189/_index|Problem 1189]]
the theorem gives a leading term for the logarithm of the count.
It leaves the count itself undetermined even up to a constant factor.
At fixed size it estimates the maximum reciprocal sum up to constant
factors. It gives the maximum of $n_k$ for every $k\ge5$ and the growth
exponent of its minimum. The exact minimum for general $k$ is unknown,
so the second question is only partly answered. Part (v) recovers
Sun's answer to the divisor question. The theorem gives no exact
enumeration. This review does not address the historical maximum
with $n_k\le x$.

**Depends on.**
[[../library/covering_systems/paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets/theorem_1_1|Theorem 1.1]]
uses
[[problems/covering_systems/E1189/claims/1985_01_01_simpson|Simpson's inequality]]
on minimal subcovers at their own least common multiples,
[[problems/covering_systems/E1189/claims/2019_04_09_balister_bollobas_morris_sahasrabudhe_tiba|the upper count of Balister, Bollobás, Morris, Sahasrabudhe and Tiba]]
and
[[problems/covering_systems/E1189/claims/2006_01_01_sun|Sun's divisor family]].
The lower count uses distinct choices in the digit construction of
Balister et al. The independent review supplies the needed asymptotics
without the invalid uniform estimate after their (20).

**Acceptance.** Plasma AI accepted the written result in
[Paratelligent version 1](https://paratelligent.com/research/papers/irreducible-covering-sets-a-solution-of-erds-problem-1189-N4zQ0x6W)
on 22 December 2026 UTC. The independent mathematical reviewer (GPT-6)
returned **refutation-failed** in the
[[problems/covering_systems/E1189/claims/evidence/verify/whole_claim/report|review of Theorem 1.1]].
A separate independent grader (GPT-6) upheld the verdict and
[[problems/covering_systems/E1189/claims/evidence/verify/whole_claim/grade|graded the review]] **PASS**.
Both worked in fresh contexts that day. The
[[problems/covering_systems/E1189/claims/evidence/verify/whole_claim/_index|review record]]
gives the exact extracts, exclusions and independent derivations.
The verdict includes those derivations. It does not validate the
introduction's necessity claim about all subsets or the uniform
estimate in the supporting paper. No Lean evidence enters.

**Clarification.** At the end of the reviewed Claim, the semicolon
after “classes” is now a period and the last clause is replaced by the
grader's prescribed sentence above. The frozen summary omitted the
odd-prime restriction and attributed the whole deduction to Sun's
primitivity theorem. At $p=2$ the set $\{2,4\}$ fails to cover.
For odd primes Simpson's bound forces every divisor to be used.
Theorem 1.1(v) on p. 2 already has the restriction. The wording change
leaves that statement and the problem unchanged.

**Dating and attribution.** The manuscript is dated 22 July 2026.
The 28 July submission names the Omniscience Research Agent. The
Paratelligent listing gives 27 August 2026 and the manuscript credits
Paratelligent Research Agent and Jeff Pickhardt. The authors credit
van Doorn with attaining the maximum and discuss
[[problems/covering_systems/E1189/claims/2026_07_13_snyder|Snyder's Star Fleet Math development]]
as concurrent work. The review excludes the priority discussion and
makes no finding on that development.
