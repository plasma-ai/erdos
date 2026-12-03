---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/siegel_walfisz
title: "siegelWalfisz and siegelLower: the Siegel-Walfisz theorem and Siegel's lower bound, conditional premises"
desc: |
  A conditional premise, not accepted for use, each of two inner declarations
  of the development that are not among the five theorems: its statement was
  read at the pinned commit, no check of its own has accepted it, and a result
  that uses it holds only on the condition that it does. They state
  |psi(x, chi) - delta_chi x| <= C x exp(-c sqrt(log x)) for every Dirichlet
  character chi mod q with q <= (log x)^A, and |L(1, chi)| >= c q^(-eps) for
  every real nonprincipal chi mod q.
created: 2026-11-26T01:45:14Z
updated: 2026-11-26T20:37:23Z
---

***

**Source.** Four declarations in the namespace `Formalism.ZeroFreeDirichlet`
of the development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
read at its cleanup commit `fcb6eac7534875d32d68030967e2deae6d686151`: the
definitions `Formalism.ZeroFreeDirichlet.SiegelWalfisz` and
`Formalism.ZeroFreeDirichlet.SiegelLower`, both in
`src/Formalism/LandauZeroFreeBounds/SiegelWalfiszAP.lean`; the theorem
`Formalism.ZeroFreeDirichlet.siegelWalfisz`, which states the first, in
`src/Formalism/LandauZeroFreeBounds/SiegelWalfiszAPOfSiegelLower.lean`; and
the theorem `Formalism.ZeroFreeDirichlet.siegelLower`, which states the
second, in `src/Formalism/LandauZeroFreeBounds/FinalSiegel.lean`. This page
says nothing of how they read at the card's other commit. One page holds both
because the development obtains the Siegel--Walfisz theorem from Siegel's lower
bound: the one-line proof of `siegelWalfisz` applies
`siegelWalfisz_of_siegelLower`, whose header takes `SiegelLower` as its
hypothesis and concludes `SiegelWalfisz`, to `siegelLower`.

**Read status.** Claims checked: the four statements were read against the
definition they use, `Formalism.ZeroFreeDirichlet.psiChi` in the same file as
the two definitions, and Mathlib's definitions of `DirichletCharacter`,
`DirichletCharacter.LFunction` and the von Mangoldt function; no proof was
checked, and nothing was built here.

## Statement

**The Siegel--Walfisz theorem** (`siegelWalfisz`). For every real $A>0$ there
are real numbers $c>0$ and $C$ such that for every integer $q\ge1$, every
Dirichlet character $\chi$ modulo $q$ with complex values and every real
$x\ge2$ with $q\le(\log x)^A$,

$$
\bigl|\psi(x,\chi)-\delta_\chi x\bigr|\le Cx\,e^{-c\sqrt{\log x}},
$$

where $\delta_\chi=1$ if $\chi$ is the trivial character modulo $q$ and
$\delta_\chi=0$ otherwise. Here $\psi(x,\chi)$ is the development's
`psiChi χ x`, the sum of $\Lambda(n)\chi(n)$ over the integers $1\le n\le x$,
with $\Lambda$ the von Mangoldt function and $\chi(n)$ the value of $\chi$ at
the residue of $n$, which is $0$ when $q>1$ and $\gcd(n,q)>1$. The constants
$c$ and $C$ come after $A$ and before $q$, $\chi$ and $x$: they may depend on
$A$ and on nothing else. No sign is asserted for $C$; once $x\ge e$ the
range contains $q=1$, and the left side is an absolute value, so the bound
can hold only with $C\ge0$. For $x<e$ no $q\ge1$ satisfies
$q\le(\log x)^A$, and the statement says nothing. At $q=1$ the only character
is trivial and $\psi(x,\chi)$ is Chebyshev's $\psi(x)$.

**Siegel's lower bound** (`siegelLower`). For every real $\varepsilon>0$ there
is a real $c>0$ such that for every integer $q\ge1$ and every Dirichlet
character $\chi$ modulo $q$ with $\chi^2=1$ and $\chi\ne1$,

$$
c\,q^{-\varepsilon}\le|L(1,\chi)|.
$$

The hypotheses make $\chi$ a real nonprincipal character, primitive or not.
Here $L(1,\chi)$ is Mathlib's `DirichletCharacter.LFunction χ 1`, the value at
$s=1$ of the continuation of $\sum_{n\ge1}\chi(n)n^{-s}$ for $\chi$ itself.
The constant $c$ may depend on $\varepsilon$ and on nothing else.

Neither statement gives a value of its constants or asserts that they can be
computed.

The header of the definition `SiegelWalfisz` and the header of the theorem
that states it read as follows; the statement above gives the definition's body
in mathematical words.

```lean
def SiegelWalfisz : Prop

theorem siegelWalfisz : SiegelWalfisz
```

The definition `Formalism.ZeroFreeDirichlet.SiegelLower`, in
`src/Formalism/LandauZeroFreeBounds/SiegelWalfiszAP.lean`, is Siegel's lower
bound as stated above in words, and the theorem
`Formalism.ZeroFreeDirichlet.siegelLower`, in
`src/Formalism/LandauZeroFreeBounds/FinalSiegel.lean`, states it.

## The classical statements

As usually printed, the Siegel--Walfisz theorem counts primes in a
progression: for each $A>0$, uniformly for $q\le(\log x)^A$ and
$\gcd(a,q)=1$, $\psi(x;q,a)=x/\varphi(q)+O(xe^{-c\sqrt{\log x}})$, or the same
for the number $\pi(x;q,a)$ of primes with $\mathrm{li}(x)/\varphi(q)$ as the
main term, with constants that depend on $A$. The development states the
form for a single character. The form for $\psi(x;q,a)$ follows from it by
the orthogonality of the characters modulo $q$; the form for $\pi(x;q,a)$
needs, besides, the removal of the prime powers and a partial summation. The
file that states it also defines $\psi(x;q,a)$ and states no theorem about it.
The development's statement covers every character, primitive or not,
including the trivial one.

Siegel's theorem is usually printed for real primitive characters, as
$L(1,\chi)>c(\varepsilon)q^{-\varepsilon}$; the development's statement covers
every real nonprincipal character, primitive or not, and bounds the absolute
value of $L(1,\chi)$. As classically proved, each theorem has a constant that
is not effective, since Siegel's $c(\varepsilon)$ is not.

## Standing

A conditional premise, not accepted for use, each of the two: its statement
was read at the pinned cleanup commit, no check of its own under the rule of
`docs/anatomy.md` "Tiers" has accepted it, and a result that uses it holds only
on the condition that it does. The development states them and contains proof
terms for both theorems. The proof term of `siegelWalfisz` is one line, which
applies another statement of the development, `siegelWalfisz_of_siegelLower`,
to `siegelLower`; that of `siegelLower` applies another statement,
`siegel_theorem_of`, to further statements of the development. Neither was
read further, and this page says nothing of what they rest on. The axioms that
the proofs of the two theorems depend on were not checked. They are not among
the five theorems that the source card's exception covers, and the exception
confers nothing on them.

## Bears on

No page of this corpus uses these statements.
