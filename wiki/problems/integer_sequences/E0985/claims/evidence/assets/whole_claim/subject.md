# Mathematical subject for Problem 985

Frozen 2026-12-22 00:30 UTC.

# wiki/problems/integer_sequences/E0985/_index.md

**Statement.** Is it true that, for every prime $p$, there is a prime $q<p$
which is a primitive root modulo $p$?

**Statement (modified).** Is it true that, for every prime $p>2$, there is a
prime $q<p$ which is a primitive root modulo $p$?

**Notes.** The erdosproblems.com wording quantifies over every prime $p$ and
fails at the smallest one: no prime is smaller than $2$, so $p=2$ has no prime
primitive root $q<p$. A comment of 17 August 2025 by Woett in
erdosproblems.com's [discussion
thread](https://www.erdosproblems.com/forum/thread/985) makes this remark, that
$p>2$ is required, and the [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/985.lean)
assumes $p\ne2$. The change inserts "$>2$" after "every prime $p$"; nothing
else changes. The defect is already in the poser's text: Erdős asks the
question for every prime with no restriction, in [Er61e], p. 11, and in
[Er65b], printed p. 233: "As far as I know it is not even known whether to
every $p$ there is a prime $q<p$ which is a primitive root of $p$." The
problem's standing judges the modified Statement.

**Formulation.** The erdosproblems.com wording is Erdős's question as he asks it
in [Er65b] (printed p. 233), the erdosproblems.com source, and in his 1961 note
[Er61e] (p. 11). The modified Statement asks that the least prime primitive root
of every prime $p>2$ be smaller than $p$; Artin's conjecture, which the
erdosproblems.com commentary cites, concerns a fixed base instead, and asks for
infinitely many primes $p$ to which that base is a primitive root.

# wiki/problems/integer_sequences/E0985/claims/2015_08_21_mcgown_trevino_trudgian.md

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

## Premise boundary

Use GRH for Dirichlet L-functions as an input and the precise published Theorem 1 in the argument. Check the finite computation independently by a distinct method. The supplied code is wiki/problems/integer_sequences/E0985/claims/evidence/main.py. Inspect it but do not execute the supplied code.
