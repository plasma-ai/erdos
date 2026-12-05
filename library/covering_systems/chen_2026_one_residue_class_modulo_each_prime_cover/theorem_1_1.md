---
name: covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/theorem_1_1
title: "Theorem 1.1 (claim): one least residue per prime covers every large integer at level k"
desc: |
  The manuscript's claim that for every $k\ge3$ there are least residues
  $0\le r_p<p$ such that every large $n$ is $r_p+tp$ for a prime $p$ and an
  integer $t\ge k$, the yes answer to Problem 279; unchecked here.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement (a claim)

**Theorem 1.1** (p. 1). For every integer $k\ge3$ there are a residue
$r_p$ with $0\le r_p<p$ for each prime $p$ and an integer $N$ such that
every $n\ge N$ can be written as $n=r_p+tp$ with $p$ prime and $t$ an
integer, $t\ge k$.

The manuscript adds that the use of least residues is part of the
assertion (p. 1). By its Lemma 1.2 (p. 1), for $0\le r_p<p$ such a
representation exists exactly when $n\equiv r_p\pmod p$ and $kp\le n$. A
cover at level $k$ is a cover at every lower level, so the theorem for each
fixed $k$ is the substance; the manuscript treats an arbitrary fixed
$k\ge3$.

**Source.** W. Chen, *One residue class modulo each prime can cover every
sufficiently large integer*, manuscript posted on 28 July 2026, `paper.pdf`
at the commit of 30 July 2026 of the repository WanfangChen/Erdos; the
[[covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/_index|source card]]
gives the edition read.

**Read status.** Claims checked for the statement: Theorem 1.1 and Lemma 1.2
were read clause by clause on 2026-12-05. The proof was read through once:
the case analysis of Proposition 4.1 and the controller steps of Section 3
were followed, and Proposition 2.1 and its proof were read for their
structure only. The cited analytic theorems were not checked, the Lean
development was not built, and nothing here is independently reviewed. This
page records a claim, not an accepted result.

## Proof pointer (the manuscript's own)

Sections 2--4 (pp. 3--10), assembled on p. 10. In the shifted variable
$m=n-1$, a large prime $h>k$ takes the class $1$, every other prime not
$\equiv1\pmod h$ takes the class $0$, and the primes $\equiv1\pmod h$ get
nonzero classes. Proposition 4.1 (p. 10) shows that
every large $m$ is then covered unless it is a prime or of the form $h^eu$
with $e\ge1$ and $u$ a product of primes $\equiv1\pmod h$. Section 3.1
(p. 8) covers the primes with a finite set of primes of class $1$ and a
periodic pool whose $i$-th prime takes the class of the $i$-th uncovered
prime. Proposition 2.1 (p. 3), a sieve bound uniform over the classes
already chosen, shows that fewer hard integers survive in each range
$(X_j,X_{j+1}]$ than there are controller primes in
$(X_{j+1}/h,X_j/k]$, and Lemma 3.1 (p. 9) gives each survivor its own
controller with a nonzero, mature class. The proof of the theorem itself
converts the shifted classes back to least residues (p. 10).

## Dependencies (as the manuscript cites them)

É. Fouvry and G. Tenenbaum, Trans. Amer. Math. Soc. 375 (2022), Definition
1.1 and Theorem 1.8 (a Bombieri--Vinogradov theorem for multiplicative
functions); R. de la Bretèche and G. Tenenbaum, Acta Arith. 200 (2021),
Theorem 2.1 (the Selberg--Delange method); J. Friedlander and H. Iwaniec,
*Opera de Cribro* (2010), Lemma 6.11 (the fundamental lemma of the
beta-sieve), in the form of P. Kurlberg, S. Lester and L. Rosenzweig, Forum
Math. Sigma 11 (2023), (2.5)--(2.6) and Theorem 2.2. The prime number
theorem in a fixed progression is used throughout.

## Bears on

- [[../wiki/problems/covering_systems/E0279/_index|Problem 279]]: the yes
  answer for every $k\ge3$, under the least-residue reading that the problem
  page adopts; a claim, recorded on the problem's claim page.
