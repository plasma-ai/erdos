---
name: problems/integer_sequences/E0455
title: Problem 455
desc: |
  Asks whether every sequence of primes $q_1<q_2<\cdots$ with non-decreasing
  gaps must satisfy $q_n/n^2\to\infty$.
tags:
- Number theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 455

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0455/claims/_index|claims/]]: The 4 claim pages of Problem 455, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Let $q_1<q_2<\cdots$ be a sequence of primes such that

$$
q_{n+1}-q_n\geq q_n-q_{n-1}.
$$

Must

$$
\lim_n \frac{q_n}{n^2}=\infty?
$$

**Status.**
[[problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim the limit is infinite. For a sequence indexed from zero they claim
$q_N>N^2(\log\log N)^{1/16}$ for all sufficiently large $N$, uniformly
in the sequence.

[[problems/integer_sequences/E0455/claims/1976_01_01_richter|Richter]]
proved $\liminf q_n/n^2>0.352$ [Ri76]. Erdős and Graham [ErGr80, p. 91]
cite positivity of the liminf. For the same ratio,
[[problems/integer_sequences/E0455/claims/2026_09_27_lin|Yongxi Lin]]
claims a liminf above $0.864289$ and
[[problems/integer_sequences/E0455/claims/2026_10_06_satorunet|satorunet]]
claims a bound of $0.9200$ by extending the residue argument.

On 5 October 2026 satorunet posted a claim on the erdosproblems.com
proof-claims tab whose headline bound
was Lin's $0.8642$. Once Lin's prior work was found, that claim was withdrawn
and replaced by the claim of 6 October, as the write-up of 6 October records. It
has no page of its own, since the replacing page discloses it. That write-up
also credits two earlier working notes: a report of 28 July 2026 at
erdosproblemaday.com (Patrick White with Claude, Anthropic) and an issue of 24
September 2026 in the GitHub repository the-omega-institute/trureturing
(produced with Codex CLI). Each claims the constant $0.5434$ by sharpening
Richter's argument. The issue also excludes periodic second-difference words of
period at most $n^{1/4-\delta}$. The notes were not submitted to
erdosproblems.com, and their constant is below Lin's claimed bound. They are
recorded here without pages of their own.

**Source.** [erdosproblems.com/455](https://www.erdosproblems.com/455), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #455,
https://www.erdosproblems.com/455.

**References.**

- [Ri76] Richter, Bernd, Über die Monotonie von Differenzenfolgen. Acta Arith.
  30 (1976), 225--227; $\liminf q_n/n^2\ge1/2.84010\ldots=0.3521\ldots$.
  Library home:
  [[../library/integer_sequences/richter_1976_uber_die_monotonie_von_differenzenfolgen/_index|richter_1976_uber_die_monotonie_von_differenzenfolgen]].
- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique 28
  (1980); the question, with Richter's $\liminf q_n/n^2>0$, on printed p. 91,
  the erdosproblems.com source key. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].

**Formalization.** The file
[`ErdosProblems/455.lean`](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc/FormalConjectures/ErdosProblems/455.lean)
of formal-conjectures, at the commit of 18 September 2026 that last changed it,
states the question as `erdos_455` under `category research open` and
Richter's bound as `erdos_455.variants.liminf`, $\liminf q_n/n^2>0.352$ in
$[0,\infty]$, under `category research solved`. Both bodies are `sorry`.
Lin claims a Lean proof of the `liminf` variant and a sharper bound.
Howe and coauthors claim Lean proofs
of the limit and the uniform finite estimate.

## Current assessment

The
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|claimed uniform bound]]
uses the entropy of second differences to control even aperiodic gaps.
The sieve for quadratic graphs uses OpenAI's unrefereed zero-free region
$\Re s>7/8$ for Dirichlet $L$-functions. The assessment covers the cited
bounds, the December 2026 preprint and the Lean statements through
20 December 2026. The new proofs have not been independently verified here.

## Known Results

Write $d_n=q_{n+1}-q_n$ for
an increasing prime sequence. Suppose $e_n=d_{n+1}-d_n$ is eventually
periodic with period $h$. Start after periodicity begins, let $E$
be one period's sum, and $D$ the next block sum of $h$ first
differences. At period boundaries,
$$
 Q(t)=q+tD+hE\,t(t-1)/2.
$$
Indeed successive block increments are $D,D+hE,D+2hE,\ldots$.
At $t=2q$, both nonconstant terms are divisible by the initial prime
$q$; the resulting term exceeds $q$, since the sequence increases.
It is composite, a contradiction.

A deterministic finite mechanism forcing eventual periodicity of second
differences therefore cannot construct an infinite prime sequence. This recovers
the periodic-word obstruction in the page's account. It does not exclude
aperiodic bounded second differences or prove $q_n/n^2\to\infty$ under
nondecreasing prime gaps.

The earlier fixed lower bounds alone give no rate of divergence.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/banks_2014_consecutive_primes_tuples/_index|banks_2014_consecutive_primes_tuples]]
- [[../library/integer_sequences/banks_2014_consecutive_primes_tuples/corollary_1|banks_2014_consecutive_primes_tuples / corollary_1]]
- [[../library/integer_sequences/bruedern_2017_local_oscillations_moderately_dense_sequences_primes/_index|bruedern_2017_local_oscillations_moderately_dense_sequences_primes]]
- [[../library/integer_sequences/bruedern_2017_local_oscillations_moderately_dense_sequences_primes/theorem_1|bruedern_2017_local_oscillations_moderately_dense_sequences_primes / theorem_1]]
- [[../library/integer_sequences/bruedern_2017_local_oscillations_moderately_dense_sequences_primes/theorem_2|bruedern_2017_local_oscillations_moderately_dense_sequences_primes / theorem_2]]
- [[../library/integer_sequences/bruedern_2017_local_oscillations_moderately_dense_sequences_primes/theorem_3|bruedern_2017_local_oscillations_moderately_dense_sequences_primes / theorem_3]]
- [[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/_index|howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps]]
- [[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps / theorem_1]]
- [[../library/integer_sequences/richter_1976_uber_die_monotonie_von_differenzenfolgen/_index|richter_1976_uber_die_monotonie_von_differenzenfolgen]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/_index|niedzielski_2026_formal_conjectures_proofs]]

<!-- END problem library links -->
