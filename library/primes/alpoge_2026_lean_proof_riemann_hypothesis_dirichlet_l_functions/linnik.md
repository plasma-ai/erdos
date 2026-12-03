---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik
title: "linnik: Linnik's theorem on the least prime in a progression, a conditional premise"
desc: |
  A conditional premise, not accepted for use: an inner declaration of the
  development, not one of the five theorems, whose statement was read at the
  pinned commit and which no check of its own has accepted, so a result that
  uses it holds only on the condition that it does. It states that there are
  real C, L > 0 with p(a, q) <= C q^L whenever a, q >= 1 and gcd(a, q) = 1,
  where p(a, q) is the least prime p = a mod q; no value of C or L is stated.
created: 2026-11-26T01:45:14Z
updated: 2026-11-26T20:37:23Z
---

***

**Source.** Three declarations of the development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
read at its cleanup commit `fcb6eac7534875d32d68030967e2deae6d686151`: the
definition `GlobalTheory.Published.Linnik` and the theorem
`GlobalTheory.Published.linnik_iff_exists_prime`, both in
`src/Development/AbelianVarietyTheory/PublishedTheorems/PublishedFoundations/PrimesInProgressionNonempty.lean`,
and the theorem `UpperTheory.Lit.linnik`, which states the definition, in
`src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean`.
This page says nothing of how they read at the card's other commit.

**Read status.** Claims checked: the three statements were read against the
definitions they use, `GlobalTheory.Published.leastPrimeMod` and
`GlobalTheory.Published.primesInProgression` in the same file as the
definition, and Mathlib's `Nat.ModEq` and `Nat.Coprime`; no proof was
checked, and nothing was built here.

## Statement

There are real numbers $C>0$ and $L>0$ such that, for all integers $a\ge1$ and
$q\ge1$ with $\gcd(a,q)=1$, the least prime $p\equiv a\pmod q$ satisfies
$p\le Cq^L$, where $q^L$ is the real power with real exponent $L$. The
constants come first, so one pair $(C,L)$ serves every $a$ and every $q$.

Here the least prime is the development's `leastPrimeMod a q`: the infimum, in
the natural numbers, of the set `primesInProgression a q` of the primes
congruent to $a$ modulo $q$. Lean gives the infimum of the empty set the value
$0$; when $\gcd(a,q)=1$ the set is not empty, by Dirichlet's theorem. The
equivalent form `linnik_iff_exists_prime` says the same without that
definition: there are real $C>0$ and $L>0$ such that for all such $a$ and $q$
some prime $p\equiv a\pmod q$ has $p\le Cq^L$.

The statement asserts only that $C$ and $L$ exist. It gives no value of either
and does not assert that they can be computed.

The header of the definition and the header of the theorem that states it read
as follows; the statement above gives the definition's body, and the right side
of the equivalence `linnik_iff_exists_prime`, in mathematical words.

```lean
def Linnik : Prop

theorem linnik : GlobalTheory.Published.Linnik
```

## The classical statement

As usually printed, Linnik's theorem is this statement: absolute constants $C$
and $L$ bound the least prime in every reduced residue class modulo $q$ by
$Cq^L$. Its constants are effective, and later work gives explicit admissible
values of $L$; the development's statement asserts neither. It takes every
representative $a\ge1$ of a class, and the least prime depends only on the
class.

## Standing

A conditional premise, not accepted for use: its statement was read at the
pinned cleanup commit, no check of its own under the rule of `docs/anatomy.md`
"Tiers" has accepted it, and a result that uses it holds only on the condition
that it does. The development states it and contains proof terms for
`UpperTheory.Lit.linnik` and for the equivalence. The proof of `linnik` was
not read beyond its first line, which applies another statement of the
development, `UpperTheory.Lit.exists_prime_modEq_le_rpow_of_primesRel`, to a
further one, `GlobalTheory.Lin.primesRel_holds`; this page says nothing of
what those statements rest on. The three-line proof of the equivalence was not
checked, and the axioms that the proofs of the two theorems depend on were not
checked. They are not among the five theorems that the source card's exception
covers, and the exception confers nothing on them.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0694/_index|Problem 694]]: two
  outside Lean files that the problem page records declare Linnik's theorem
  as the axiom `linnik_dvd`, at line 430 of
  [`Erdos/P694/Proof.lean`](https://github.com/Shashi456/erdos-formalizations/blob/286f856aa3fc08957b80950fd18a45aab8d045ea/Erdos/P694/Proof.lean)
  in the account Shashi456 and at line 2222 of
  [`problems/694/Erdos694.lean`](https://github.com/Jayyhk/erdos-lean/blob/243ebaad1251bf16dd97b78c820da52420df2f6d/problems/694/Erdos694.lean)
  in the account Jayyhk: there are a real $C\ge1$ and a natural number
  $L\ge1$ such that for every natural number $M\ge1$ some prime $\ell$ with
  $M\mid\ell-1$ has $\ell\le CM^L$, a power with natural exponent. The axiom
  follows from this statement in one step, at statement level. Take the
  development's $C,L>0$ and, for $M\ge1$, take $a=1$ and $q=M$, which satisfy
  $1\le a$, $1\le q$ and $\gcd(1,M)=1$: the equivalent form gives a prime
  $\ell\equiv1\pmod M$ with $\ell\le CM^L$, and $M\mid\ell-1$ since $\ell\ge2$.
  Replace $L$ by its ceiling $L'=\lceil L\rceil$, a natural number at least $1$
  since $L>0$, and $C$ by $C'=\max(C,1)\ge1$; since $M\ge1$ and $L\le L'$,
  $CM^L\le C'M^L\le C'M^{L'}$, and the real power $M^{L'}$ with exponent
  $L'$ is the natural power. The two have not been joined in one build, and
  their toolchains differ: Lean `v4.27.0` and `v4.28.0` at those revisions,
  `v4.37.0-rc1` at the cleanup commit. The problem's standing rests on the
  accepted note that answers it, which uses Linnik's published theorem; it
  does not change.
