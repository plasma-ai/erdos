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
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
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

**Status.** Wang and OpenAI Codex claim counterexamples with fixed
residue sets for which the logarithmic averages have different lower and
upper limits. Davenport and Erdős's theorem on sets of multiples gives
a positive answer when $X_n=\{0\}$ for every $n\in A$.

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

[[../library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/_index|Wang's manuscript]]
claims lower logarithmic density at most $177/200$ and upper logarithmic
density at least $49/50$. OpenAI Codex claims a lower limit of zero
and an upper limit of at least $99/100$ using
[[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample|deterministic weights]].
Each construction would use a single fixed system for all cutoffs.

The positive case $X_n=\{0\}$ for all $n\in A$, in which $B$ is the set of
integers that are not proper multiples of a member of $A$, is settled by
Davenport and Erdős's 1936 theorem that a set of multiples has a logarithmic
density, together with Behrend's theorem for the primitive set by which the
proper multiples differ from all multiples; it is recorded as an accepted
partial claim with refereed evidence on its
[[problems/divisors/E0486/claims/1936_01_01_davenport_erdos|claim page]],
with the authors' elementary proof of 1951 as a second publication. Wang's
construction uses many residues per modulus and lies outside this case.

The comparison on 2026-12-20 covered the December Lean submission to the
Justin Sun Prize and Wang's recorded claim. Neither construction has been
independently verified here.

## Progress

Wang's
[[../library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/_index|proposed counterexample]]
uses finite probabilistic deletion blocks. At each sufficiently large dyadic
scale, many integers in a short interval are deleted by already-active moduli,
while the completed periodic footprint of those residue classes is
stretched-exponentially small. A gliding-hump construction places long runs of
these blocks between recovery gaps to produce two distinct limiting
regimes for the logarithmic averages. In Codex's construction, periodic
weights control the cost of deleting whole intervals.

## Known Results

Davenport and Erdős (1936, Theorem 1(a); 1951, elementary proof): the set of
multiples of any sequence has a logarithmic density, so $B$ has one whenever
$X_n=\{0\}$ for every $n\in A$; see the
[[problems/divisors/E0486/claims/1936_01_01_davenport_erdos|claim page]].

Claimed by Wang (2026, Theorem 1.1; unrefereed manuscript): there are fixed
infinite $A\subseteq\mathbb N$ and fixed $X_n\subseteq\mathbb Z/n\mathbb Z$
such that the associated survivor set $B$ satisfies

$$
\liminf_{x\to\infty}\frac1{\log x}
  \sum_{\substack{m<x\\m\in B}}\frac1m
\leq\frac{177}{200}
<\frac{49}{50}
\leq
\limsup_{x\to\infty}\frac1{\log x}
  \sum_{\substack{m<x\\m\in B}}\frac1m.
$$

In particular, $B$ would have no logarithmic density.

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

<!-- END problem library links -->
