---
name: covering_systems/paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets/theorem_1_1
title: Theorem 1.1 on irreducible covering sets
desc: |
  The number of irreducible sets of size $k$ has the same leading
  logarithmic asymptotic as the count of minimal systems. The largest
  modulus has maximum $3\cdot2^{k-3}$ and minimum $k^{1+o(1)}$.
created: 2026-12-22T05:10:47Z
updated: 2026-12-22T05:10:47Z
---

# Theorem 1.1 on irreducible covering sets

***

## Statement

Paratelligent Research Agent and Jeff Pickhardt,
[[covering_systems/paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets/_index|Irreducible Covering Sets]],
version 1, 22 July 2026, Theorem 1.1, p. 2.

Count unordered sets of $k$ distinct integers greater than one.
Each modulus must admit a residue such that the chosen classes together
cover $\mathbb Z$. Irreducibility means that no proper subset admits
any covering assignment. There is no covering set of size at most four.
Irreducible sets exist for every integer $k\ge5$.

Let $I(k)$ count the irreducible sets. Among them let $m(k)$ and
$M(k)$ be the minimum and maximum of the largest modulus, and let
$R(k)$ be the maximum of the sum of the reciprocals. With natural
logarithms put $\tau=\sum_{e\ge1}\log^2(1+1/e)$. The theorem gives

$$
\log I(k)\sim\frac{4\sqrt{\tau}}{3}\frac{k^{3/2}}{\sqrt{\log k}},
\qquad R(k)=\Theta(\log k)
$$

as $k\to\infty$. For every $k\ge5$ and one absolute constant $C$,

$$
M(k)=3\cdot2^{k-3},\qquad
k+1\le m(k)\le Ck(\log k)^2.
$$

In particular $m(k)=k^{1+o(1)}$. For every odd prime $p$, all the
divisors greater than one of $2^{p-1}p$ together form an irreducible
covering set. These integers are distinct as $p$ varies.

## Proof and qualifications

**Irreducibility and the maximum (§§2–4).** Put
$F(N)=\sum_p v_p(N)(p-1)$. Simpson requires at least $1+F(N)$
classes for a minimal covering system with least common multiple $N$.
Lemma 3.1 gives a sufficient test on a coverable set. If every proper
subset $T$ has size at most $F(\operatorname{lcm}T)$, any minimal
subcover of a proper subset would violate that inequality. The
introductory necessity claim on p. 1 fails for the full set. For
example $\{2,3,4,6,12\}$ is irreducible and $5>F(12)=4$.

For $F(N)\le3$, the only possibilities are $1,2,3,4,6,8$, each
with fewer than $1+F(N)$ divisors above one. For arbitrary size a
power of two also has too few. An odd prime factor forces
$N/2^{F(N)}\le3/4$, giving the upper bound for $M(k)$. With $r=k-3$,
the powers $2^j$ for $1\le j\le r$ together with $3,3\cdot2^{r-1}$
and $3\cdot2^r$ attain it.

**Small moduli and reciprocal mass (§§5–7).** Prime-power digits
give congruences by the Chinese remainder theorem. One class for each
nonzero digit covers vectors whose first nonzero digit has that value.
Adding selected second digits lets the weights $p-1$ sum to exactly
$k-1$. Squarefree factors on smaller primes distinguish the moduli.
The last prime block forces the necessary least common multiple
when all its classes occur. This gives the proper-subset bound even
with a smaller final covering class. The $O(P^2)$ estimate across
pp. 11–12 for first digits applies outside the last block. For the
last prime $P$, (6.10) allows $O(P^2\log P)$, as needed in (6.11).
Including all squarefree factors below each small prime gives
reciprocal mass $\gg\log k$. Counting prime powers in a factorial
supplies the bounded error in (7.3). The harmonic sum gives the upper
bound.

**Counting (§8).** The upper bound counts all minimal systems, allowing
repeated moduli. In the lower bound each coordinate has enough choices
of earlier digits to distinguish the classes and avoid the center.
Extending the construction by binary digits reaches every large size.
Equation (8.6) uses different moduli from the extension in the proof of
Proposition 5.1 of Balister et al. The review checks the new extension
directly. Distinctness and the at most $(k!)^2$ systems per set together
cost only $O(k\log k)$ in the logarithm.

In [Balister et al., arXiv:1904.04806v2](https://arxiv.org/pdf/1904.04806v2),
p. 20, the uniform bound after (20) fails. Write $a_e=\log(1+1/e)$.
At $x=2e$ only $p=2$ contributes for large $e$. The sum has order
$x/\log x$, exceeding the proposed $O(x/\log^2 x)$. The substitution
in (21) also has a zero denominator at $x=1/a_e$. The review splits
the sums at $e=\sqrt x$ and bounds the tails before taking limits.
It obtains frame size $\sim\tau x^2/(2\log x)$ and log count
$\sim\tau^2 x^3/(3\log^2 x)$, yielding the stated constant.

**Divisors (§9).** Sun gives primitivity for $n=2^{p-1}p$ with
$p$ an odd prime. A minimal subcover on these divisors must have
least common multiple $n$, since otherwise a proper divisor of $n$
would be a covering number. Simpson then requires $1+F(n)=2p-1$
classes, accounting for every divisor above one.

## Reading depth

**Read status.** Proof verified for the opening assertions and parts
(i)–(v) with the independent derivations in the
[[../wiki/problems/covering_systems/E1189/claims/evidence/verify/whole_claim/report|written review]]
and
[[../wiki/problems/covering_systems/E1189/claims/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026. The readers studied pp. 1–17 through §9,
excluding §1.1 and Remark 4.1. The external upper count and Simpson's
bound were checked at statement depth in Balister et al., Theorems
1.1 and 2.4. The readers verified the needed digit correspondence
and Lemmas 5.3 and 6.2. The printed proofs of Lemma 5.5 and
Proposition 5.1 were only partially verified. The review gives its
own derivation of the estimates used here. It takes Sun's
[Theorem 1.4(i)](https://arxiv.org/pdf/math/0601017v2) at statement
depth and checks the divisor family directly as well.

## Bears on

- [[../wiki/problems/covering_systems/E1189/_index|Problem 1189]]
  uses the size-$k$ estimates. The count is on the logarithmic scale.
  The result leaves exact enumeration and the general exact value
  of $m(k)$ undetermined. The cutoff $n_k\le x$ is outside this review.
