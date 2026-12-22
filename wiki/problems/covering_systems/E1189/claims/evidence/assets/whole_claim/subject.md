# Problem 1189

Frozen 2026-12-22 04:56:46 UTC. The contract was `docs/verification.md`.
No native L-claims are consumed.

## wiki/problems/covering_systems/E1189/_index.md

**Statement.** Call a set of distinct integers $1<n_1<\cdots<n_k$ a covering set
if there is a choice of $a_i\pmod{n_i}$ for $1\leq i\leq k$ such that every
integer satisfies at least one of these congruences. A set is an irreducible
covering set if no proper subset is a covering set.

How many irreducible covering sets of size $k$ are there?

What is the minimum and maximum that $n_k$ can be?

Determine or estimate $\max \sum\frac{1}{n_i}$, where the maximum ranges over
all irreducible covering sets of size $k$.

Are there infinitely many $n$ such that the divisors of $n$ (which are $>1$)
form an irreducible covering set?

**Formulation.** erdosproblems.com's third question departs from Erdős's. The
1980 survey [Er80], printed p. 95, takes an irreducible covering system
$1<n_1<\cdots<n_k\le x$ and asks to determine or estimate
$\max\sum1/n_i$, a maximum over systems whose largest modulus is at most
$x$; the erdosproblems.com version ranges over irreducible covering sets of size
$k$.

## wiki/problems/covering_systems/E1189/claims/2026_07_28_pickhardt.md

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
minimal covering systems with $k$ classes; the fifth part restates Sun's theorem
that the divisors of $2^{p-1}p$ above one form an irreducible covering set.

## Written proof

Paratelligent Research Agent and Jeff Pickhardt, Irreducible Covering Sets,
22 July 2026, Paratelligent manuscript version 1, pap_N4zQ0x6W.
https://paratelligent.com/research/papers/irreducible-covering-sets-a-solution-of-erds-problem-1189-N4zQ0x6W
The extract was pickhardt.pdf, pp. 1–17 through §9 excluding §1.1 and Remark 4.1.
The subject is all of Theorem 1.1 for the size-k formulation.

## External premises

Section 2 states the inputs. The reading copies retain original pagination.

- [1] Balister, Bollobás, Morris, Sahasrabudhe and Tiba, arXiv:1904.04806v2,
  16 November 2022, bbmst.pdf pp. 1–4 and 17–21. Theorem 1.1, Proposition
  5.1 and its proof, Lemmas 5.3, 5.5 and 6.2, Definition 5.4 and (21).
- [2] Simpson, Acta Arith. 45 (1985), 145–152. See §2 Theorem 2.1
  and the geometric statement in [1], Theorem 2.4.
- [3] Z.-W. Sun, arXiv:math/0601017v2, 9 September 2006, sun.pdf
  pp. 1–4, Definitions 1.1 and 1.2 and Theorem 1.4(i).
- The prime number theorem gives π(x) ∼ x/log x. For every integer n > 1
  there is a prime strictly between n and 2n (Bertrand's postulate).
  Residues for pairwise coprime moduli specify a unique class modulo
  their product (Chinese remainder theorem).
