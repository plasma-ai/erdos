---
name: problems/integer_sequences/E0455
title: Problem 455
desc: |
  Every increasing prime sequence with nondecreasing gaps satisfies
  $q_n/n^2\to\infty$. Howe, Huffman, Kohlmeyer and Kruer give a
  uniform lower bound for finite lists.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:43:40Z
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

**Status.** Yes.
[[problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
give $q_N>N^2(\log\log N)^{1/16}$ for all sufficiently large $N$,
uniformly over lists $q_0<\cdots<q_N$ with nondecreasing gaps.
Applying this to the first $n$ terms with $N=n-1$ gives

$$
\frac{q_n}{n^2}>
\left(1-\frac1n\right)^2(\log\log(n-1))^{1/16}\to\infty.
$$

The written proof here uses
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|Alpöge's Dirichlet nonvanishing theorem]]
in Lemma 6.

**Earlier bounds.**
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
- [HHKK26] W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer,
  [[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/_index|Superquadratic growth of sequences of primes with nondecreasing gaps]].
  Hexagon 2612.03252v1, 17 December 2026.

**Formalization.** The file
[`ErdosProblems/455.lean`](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc/FormalConjectures/ErdosProblems/455.lean)
of formal-conjectures, at the commit of 18 September 2026 that last changed it,
states the question as `erdos_455` under `category research open` and
Richter's bound as `erdos_455.variants.liminf`, $\liminf q_n/n^2>0.352$ in
$[0,\infty]$, under `category research solved`. Both bodies are `sorry`.
Lin claims a Lean proof of the `liminf` variant and a sharper bound.
Howe and coauthors claim Lean proofs of the limit and the uniform
finite estimate. The review here concerns the written proof.

## Current assessment

[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|Theorem 1]]
allows equal consecutive gaps. The primes need not be consecutive,
and a finite list need not extend to an infinite sequence. If its
last term were too small, the second differences would have low
entropy. Divisibility by small primes forces a larger lower bound
on the information they convey about the current prime and gap.

The sieve for quadratic graphs uses a root count in
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6|Lemma 6]].
The printed proof cites OpenAI's zero-free region. The
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/review|reviewed proof]]
uses the Dirichlet theorem of Alpöge instead. Its nonvanishing
on a complex disk applies directly to the nonprincipal characters
needed, including imprimitive ones. No result on general Hecke
$L$-functions enters this argument.

The external OPEN label is the one recorded in the earlier claims.
The source assessment through 20 December 2026 covered the earlier
bounds, the December manuscript and the Lean statements. The written
review of 22 December 2026 covers the full argument with this change
and the shift to one-based indexing.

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
- [[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/_index|howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps / evidence/verify/whole_claim/_index]]
- [[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps / theorem_1]]
- [[../library/integer_sequences/richter_1976_uber_die_monotonie_von_differenzenfolgen/_index|richter_1976_uber_die_monotonie_von_differenzenfolgen]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/_index|niedzielski_2026_formal_conjectures_proofs]]

<!-- END problem library links -->
