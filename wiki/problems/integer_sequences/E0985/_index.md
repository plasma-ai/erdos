---
name: problems/integer_sequences/E0985
title: Problem 985
desc: |
  Asks whether every prime $p>2$ has a primitive root modulo $p$ that is a prime
  $q<p$. The erdosproblems.com wording also includes $p=2$, where it fails.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:40:59Z
---

# Problem 985

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0985/claims/_index|claims/]]: Claims about the existence of a smaller prime primitive root for every odd prime modulus.

***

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

**Status.** Yes for every prime $p>2$.
[[problems/integer_sequences/E0985/claims/2015_08_21_mcgown_trevino_trudgian|McGown, Treviño and Trudgian's explicit bound]]
gives a prime primitive root below $\sqrt p-2$ for every prime $p>2791$.
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|Alpöge's proof of the generalized Riemann hypothesis for Dirichlet $L$-functions]]
supplies the hypothesis of their theorem. A direct check covers all
405 odd primes through $2791$.

**Source.** [erdosproblems.com/985](https://www.erdosproblems.com/985), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #985,
https://www.erdosproblems.com/985.

**References.**

- [Er61e] Erdős, P., Számelméleti megjegyzések I (Remarks on number theory I).
  Mat. Lapok 12 (1961), 10--17; p. 11. Library home:
  [[../library/integer_sequences/erdos_1961_szamelmeleti_megjegyzesek/_index|erdos_1961_szamelmeleti_megjegyzesek]].
- [Er65b] Erdős, P., Some recent advances and current problems in number
  theory. Lectures on Modern Mathematics, Vol. III, Wiley (1965), 196-244;
  printed p. 233. Library home:
  [[../library/number_theory/erdos_1965_recent_advances_current_problems_number_theory/_index|erdos_1965_recent_advances_current_problems_number_theory]].
- [He86b] Heath-Brown, D. R., Artin's conjecture for primitive roots. Quart. J.
  Math. Oxford Ser. (2) (1986), 27-38.
- [Ho67b] Hooley, Christopher, On Artin's conjecture. J. Reine Angew. Math.
  (1967), 209-220.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/985.lean).

## Current assessment

**Every odd prime.** McGown, Treviño and Trudgian's Theorem 1 bounds
the least *prime* primitive root, so for $p>2791$ it gives the required
prime $q<\sqrt p-2<p$. Their proof uses the published computation by
Cohen, Oliveira e Silva and Trudgian. For each prime $3\le p\le2791$,
Plasma AI's
[[problems/integer_sequences/E0985/claims/evidence/_index|finite check]]
finds a prime $q<p$ of order $p-1$ modulo $p$. At $p=2791$ the least
such $q$ is $53$, which exceeds $\sqrt{2791}$.
The erdosproblems.com wording fails at $p=2$.

**The least prime primitive root.** Under the generalized Riemann hypothesis,
Shoup (*Searching for primitive roots in finite fields*, Math. Comp. 58
(1992), 369-380) bounds the least primitive root of a prime $p$ by
$\ll(\omega(p-1)\log\omega(p-1))^4(\log p)^2$, and Martin (*The least prime
primitive root and the shifted sieve*, Acta Arith. 80 (1997), 277-288,
Corollary 3.1) rederives this bound, credited there to Shoup for prime
moduli, for the least prime primitive root, which is therefore below $p$ for
every sufficiently large $p$. Unconditionally, Nongkynrih (*On prime primitive
roots*, Acta Arith. 72 (1995), 45-53) bounds the least prime primitive root by
$(\log p)^{O(\log_3 p/\log_4 p)}$ for almost all $p$, and Martin's Theorem 1
improves this to a fixed power of $\log p$ for all prime powers up to $Y$
outside a set of $O(Y^\varepsilon)$ of them. The published asymptotic bounds
give either an unspecified threshold or an exceptional set.

**The release on Artin's conjecture.** The OpenAI mathematics release's
manuscript *Primitive roots for every admissible integer base* (4 October
2026; folder
`preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026`
of [github.com/openai/math](https://github.com/openai/math/tree/adc7f1241/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026),
pinned by that link) states that every integer $a$ other than $-1$ and the
squares is a primitive root modulo at least $c_a x/(\log x)^2$ primes in
$(x,2x)$ for all large $x$, the infinitude part of Artin's conjecture for
every admissible base; of the references above, [Ho67b] proves that
conjecture under the generalized Riemann hypothesis and [He86b] shows that
it can fail for at most a few prime or squarefree bases. It is a fixed-base
statement and background to this problem: the question here quantifies over
every prime $p>2$ and asks for some prime primitive root below $p$, which the
manuscript does not address. The release lists no Lean for it; its card is
[[../library/integer_sequences/openai_2026_primitive_roots_admissible_integer_base/_index|openai_2026_primitive_roots_admissible_integer_base]],
whose note for this problem records it as background, nothing in it is
verified in this corpus, and it has no claim page.

**The release's zero-free regions.** The release's manuscripts *The
Quasi-Riemann Hypothesis* (30 September and 5 October 2026) and *Uniform
exclusion of Landau-Siegel zeros* (1 October 2026), with the cards
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8]],
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12]]
and
[[../library/primes/openai_2026_uniform_exclusion_landau_siegel_zeros/_index|openai_2026_uniform_exclusion_landau_siegel_zeros]],
claim zero-free half-planes for Dirichlet $L$-functions and an exclusion of
Landau-Siegel zeros. The two Quasi-Riemann cards link this problem because
such a half-plane is the kind of input that the conditional bound above
takes from the generalized Riemann hypothesis, and the
Landau-Siegel card records that its theorem does not apply here, since a prime
primitive root below $p$ calls for bounds on character sums over primes that
the theorem does not give; the manuscripts state no result on this problem,
no deduction from them is recorded here, and they have no claim page.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/erdos_1961_szamelmeleti_megjegyzesek/_index|erdos_1961_szamelmeleti_megjegyzesek]]
- [[../library/integer_sequences/erdos_1961_szamelmeleti_megjegyzesek/problem_p11|erdos_1961_szamelmeleti_megjegyzesek / problem_p11]]
- [[../library/integer_sequences/openai_2026_primitive_roots_admissible_integer_base/_index|openai_2026_primitive_roots_admissible_integer_base]]
- [[../library/integer_sequences/openai_2026_primitive_roots_admissible_integer_base/theorem_1_1|openai_2026_primitive_roots_admissible_integer_base / theorem_1_1]]
- [[../library/integer_sequences/openai_2026_primitive_roots_admissible_integer_base/theorem_1_2|openai_2026_primitive_roots_admissible_integer_base / theorem_1_2]]
- [[../library/integer_sequences/openai_2026_simultaneous_primitive_roots_conditional_lower_bound_prime_bases/_index|openai_2026_simultaneous_primitive_roots_conditional_lower_bound_prime_bases]]
- [[../library/integer_sequences/openai_2026_simultaneous_primitive_roots_conditional_lower_bound_prime_bases/theorem_1_1|openai_2026_simultaneous_primitive_roots_conditional_lower_bound_prime_bases / theorem_1_1]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / l_function_eq_zero_re]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/corollary_1_2|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12 / corollary_1_2]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/theorem_1_1|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12 / theorem_1_1]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8 / theorem_1_1]]
- [[../library/primes/openai_2026_uniform_exclusion_landau_siegel_zeros/_index|openai_2026_uniform_exclusion_landau_siegel_zeros]]

<!-- END problem library links -->
