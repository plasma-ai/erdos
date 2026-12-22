---
name: problems/divisors/E0486
title: Problem 486
desc: |
  Asks whether, for any $A\subseteq\mathbb{N}$ and sets
  $X_n\subseteq\mathbb{Z}/n\mathbb{Z}$, the integers $m$ with
  $m\notin X_n\pmod n$ for all $n\in A$ with $m>n$ must have a logarithmic
  density.
tags:
- Number theory
- Primitive sets
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:39:02Z
---

# Problem 486

[[problems/divisors/_index|..]]

[[problems/divisors/E0486/claims/_index|claims/]]: The 3 claim pages of Problem 486, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $A\subseteq \mathbb{N}$, and for each $n\in A$ choose some
$X_n\subseteq \mathbb{Z}/n\mathbb{Z}$. Let

$$
B = \{ m\in \mathbb{N} : m\not\in X_n\pmod{n}\textrm{ for all }n\in A\textrm{ with }m>n\}.
$$

Must $B$ have a logarithmic density, i.e. is it true that

$$
\lim_{x\to \infty} \frac{1}{\log x}\sum_{\substack{m\in B\\ m<x}}\frac{1}{m}
$$

exists?

**Status.** No.
[[problems/divisors/E0486/claims/2026_07_16_wang|Shouqiao Wang]]
constructed a single fixed system for which the lower and upper
logarithmic densities differ by at least $19/200$. Davenport and
Erdős's theorem on sets of multiples gives a positive answer when
$X_n=\{0\}$ for every $n\in A$.

**Source.** [erdosproblems.com/486](https://www.erdosproblems.com/486), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #486,
https://www.erdosproblems.com/486.

**References.**

- [Be34] Besicovitch, A., On the density of certain sequences of integers. Math.
  Annalen (1934), 336-341.
- [DaEr36] Davenport, H. and Erdős, P., On sequences of positive integers. Acta
  Arithmetica (1936), 147-151.
- [DaEr51] Davenport, H. and Erdős, P., On sequences of positive integers. J.
  Indian Math. Soc. (N.S.) (1951), 19-24.
- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/486.lean).
Since 18 September 2026 that file, [at the commit of that
date](https://github.com/google-deepmind/formal-conjectures/blob/c74b753650ad69d8d3710bfd82a59240be429cdb/FormalConjectures/ErdosProblems/486.lean),
has tagged the problem research solved, crediting Wang, and linked two formal
proofs: Boris Alexeev's Lean 4.33.0 port of Wang's own formalization, and a
fork of formal-conjectures that carries Wang's development through Alexeev's
port and adds a bridge to the formal-conjectures statement. Wang's development,
Alexeev's port and the fork are linked at pinned commits from the
[[problems/divisors/E0486/claims/2026_07_16_wang|claim page]].
[[problems/divisors/E0486/claims/2026_12_14_openai_codex|OpenAI Codex's separate Lean development]]
covers the integer cutoff in formal-conjectures and the real cutoff above.

## Current assessment

[[../library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/theorem_1_1|Wang's Theorem 1.1]]
gives lower logarithmic density at most $177/200$ and upper logarithmic
density at least $49/50$. The construction uses many residues per
modulus, so it does not settle
[[problems/integer_sequences/E0025/_index|Problem 25]], which allows
only one. OpenAI Codex claims a lower limit of zero and an upper limit
of at least $99/100$ for another fixed system using
[[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample|deterministic weights]].

If $X_n=\{0\}$ for all $n\in A$, the sieve removes the proper multiples
of members of $A$. Davenport and Erdős proved in 1936 that the set of
all multiples has a logarithmic density. The difference between these
sets is primitive and has logarithmic density zero by Behrend's theorem.
Davenport and Erdős gave an
[[../library/divisors/davenport_1951_sequences_positive_integers/main_theorem|elementary proof]]
of their theorem in 1951.

## Progress

Wang chooses a finite block of congruences at each sufficiently large
scale $Q=2^j$. It excludes at least $3Q/8$ integers in
$[11Q/10,19Q/10]$ by moduli already active there. Yet the fractions of
a full period covered by the blocks are summable over $j$. Long runs
of consecutive scales drive the logarithmic average down. In the gaps
between runs the average recovers, since any finite collection of the
chosen blocks leaves more than $99/100$ of each full period uncovered.
All later moduli exceed the cutoff chosen for recovery, and no later
block can add residues to an earlier modulus.

## Known Results

Davenport and Erdős (1936, Theorem 1(a); 1951, elementary proof): the set of
multiples of any sequence has a logarithmic density, so $B$ has one whenever
$X_n=\{0\}$ for every $n\in A$; see the
[[problems/divisors/E0486/claims/1936_01_01_davenport_erdos|claim page]].

Wang (2026, Theorem 1.1) constructs a fixed infinite $A\subseteq\mathbb N$
and fixed $X_n\subseteq\mathbb Z/n\mathbb Z$ such that the associated
survivor set $B$ satisfies

$$
\liminf_{x\to\infty}\frac1{\log x}
  \sum_{\substack{m<x\\m\in B}}\frac1m
\leq\frac{177}{200}
<\frac{49}{50}
\leq
\limsup_{x\to\infty}\frac1{\log x}
  \sum_{\substack{m<x\\m\in B}}\frac1m.
$$

In particular, $B$ has no logarithmic density.

OpenAI Codex (14 December 2026) claims that the lower limit can be $0$
and the upper limit at least $99/100$ for the same choice of residues
under either $q<m$ or $q\le m$ as the rule for applying modulus $q$.
The claimed
[[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/oscillation|oscillation bounds]]
apply even to every set lying between the two survivor sets.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/davenport_1951_sequences_positive_integers/_index|davenport_1951_sequences_positive_integers]]
- [[../library/divisors/davenport_1951_sequences_positive_integers/main_theorem|davenport_1951_sequences_positive_integers / main_theorem]]
- [[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/_index|openai_codex_2026_delayed_sieve_without_logarithmic_density]]
- [[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample|openai_codex_2026_delayed_sieve_without_logarithmic_density / counterexample]]
- [[../library/integer_sequences/davenport_1936_sequences_positive_integers/_index|davenport_1936_sequences_positive_integers]]
- [[../library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/_index|wang_2026_proposed_solution_erdos_problem_486]]
- [[../library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/theorem_1_1|wang_2026_proposed_solution_erdos_problem_486 / theorem_1_1]]

<!-- END problem library links -->
