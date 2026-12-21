---
name: problems/factorials_binomials/E0398
title: Problem 398
desc: |
  Asks whether $n!=x^2-1$ has solutions only for $n=4,5,7$.
tags:
- Number theory
- Factorials
status: solved
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T03:10:22Z
---

# Problem 398

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0398/claims/_index|claims/]]: The 10 claim pages of Problem 398, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Are the only solutions to

$$
n!=x^2-1
$$

when $n=4,5,7$?

**Status.** Solved. The only solutions are $n=4,5,7$. Plasma AI accepted
[[problems/factorials_binomials/E0398/claims/2026_12_18_hartley|Jonathan S. Hartley's Lean proof]]
after replaying it and checking its statement against the question.
Six further claims of the same result are pending, including Somnath
Maiti's arXiv manuscript.
Of the six claims of December 2026, five use a height inequality from the
Lean development OpenAI published with its manuscript on Beal's conjecture.
[[problems/factorials_binomials/E0398/claims/2026_12_15_berish|Alex Berish]]
and [[problems/factorials_binomials/E0398/claims/2026_12_15_tariolle|Florent Tariolle]]
each give a Lean development.
[[problems/factorials_binomials/E0398/claims/2026_12_15_hotta|Kika Zen-U Hotta]]
gives a paper proof.
[[problems/factorials_binomials/E0398/claims/2026_12_18_hartley|Jonathan S. Hartley]]
credits those three in
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|Theorem A]].
[[problems/factorials_binomials/E0398/claims/2026_12_16_tavolieri|Chris Tavolieri]]
derives the pairs from a Lean separation theorem.
[[problems/factorials_binomials/E0398/claims/2026_12_15_goel|Dave Goel's claim]]
rests on results of another OpenAI manuscript for which no Lean proof was
found; its own Lean development takes a corollary of them and two further
inputs as hypotheses. None of these is refereed. An earlier claim of Hotta's, by
inter-universal Teichmüller theory, was registered with DataCite on 8 November
2026; it was not read and is not assessed here. The erdosproblems.com label
was FALSIFIABLE, an open problem, when read on 2026-10-07. A further solution
would be a finite witness: one
more $n$ with $n!+1$ a perfect square. A proof that none exists has no such
check. The erdosproblems.com problem page, last
edited 17 December 2026 and read on 2026-12-18, cites S. Hrovat's Palomar
registry entry for finiteness, which it calls unconditional since the
resolution of the abc conjecture, and cites Tariolle's arXiv note as a paper
that claims a proof of the conjecture; its list of proof claims was empty. Its
discussion thread, read on 2026-10-07, carries one earlier claim. This is
Ahmad Sabihi's manuscript claiming a
short elementary proof, brought there on 19 October 2025. Stijn Cambie exhibited
an error in it, and it is recorded as rejected on
[[problems/factorials_binomials/E0398/claims/2017_02_14_sabihi|its claim page]].
An arXiv manuscript of Salvador Cerdá (2015) claiming a solution was withdrawn
by its author. It is recorded on
[[problems/factorials_binomials/E0398/claims/2015_04_25_cerda|its claim page]].
Somnath Maiti's arXiv manuscript, whose version of 5 February 2026 states the
conjecture as its Theorem 2.15, is a pending claim on
[[problems/factorials_binomials/E0398/claims/2026_02_05_maiti|its claim page]].
Naciri's refereed theorem settling the 7-free and prime-power cases is an
accepted partial claim on
[[problems/factorials_binomials/E0398/claims/2025_08_15_naciri|its claim page]].

**Source.** [erdosproblems.com/398](https://www.erdosproblems.com/398), accessed
2026-09-04 and, with its discussion thread (ten comments), 2026-10-07; its
proof-claims list was empty. erdosproblems.com cites the problem from p. 77 of
Erdős and Graham's 1980 problem book. Cite as: T. F. Bloom, Erdős Problem #398,
https://www.erdosproblems.com/398.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève (1980), p. 77. Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Ma17] Matson, Robert D., Brocard's Problem 4th Solution Search Utilizing
  Quadratic Residues. Unsolved Problems in Number Theory, Logic and
  Cryptography (2017); archived copy linked from the OEIS entry A146968,
  accessed 2026-10-07.
- [Na25] A. M. Naciri, On the Brocard-Ramanujan equation with $7$-free integers
  and prime powers. Integers 25 (2025), #A71.
- [Ov93] Overholt, Marius, The Diophantine equation $n!+1=m^2$. Bull. London
  Math. Soc. (1993), 104.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/398.lean).

## Current assessment

**The question.** The erdosproblems.com formulation (accessed 2026-09-04) asks
whether $n=4,5,7$ give the only solutions of $n!=x^2-1$, the Brocard–Ramanujan
equation; the three known solutions are $4!+1=5^2$, $5!+1=11^2$ and
$7!+1=71^2$. Bloom's catalog labeled the problem falsifiable, which is a note on
the shape of the question and not a claim: a counterexample is a single further
$n$ with $n!+1$ a square, settled by one computation, whereas the expected
answer yes needs an argument. The frontmatter standing derives from the
claim pages. Hartley's is accepted in full and Naciri's in part.
Maiti's, Hotta's, Berish's, Tariolle's, Goel's and Tavolieri's are
pending. Sabihi's is rejected and Cerdá's withdrawn.

**What is known, from the erdosproblems.com remarks and the sources.** Erdős and
Graham [ErGr80] call the conjecture old, almost certainly true and, at the time,
intractable (p. 77). Overholt [Ov93] showed that a weak form of the abc
conjecture implies that the equation has only finitely many solutions.
erdosproblems.com reports, citing the OEIS, that no further solution exists
below $10^9$; the computations have gone further. Matson [Ma17] reports a search
by Legendre symbols against forty large test primes, in the manner of Berndt and
Galway, that excludes every $7<n\le10^{12}$, and the OEIS entry A146968 records,
citing a 2020 program of Andrew Epstein and Jacob Glickman, that no further
solution exists with $n\le10^{15}$; that last bound is the program's report as
the OEIS and the erdosproblems.com thread (comment of 18 April 2026) relay it,
and no write-up of it is held here. Naciri [Na25] proves finiteness under side
conditions on the cofactors of $n!=(x-1)(x+1)$: for each $k\ge2$ only finitely
many solutions have $x+1$ or $x-1$ $k$-free, with the three known pairs the only
possible solutions when $k=7$; and for each $l\ge2$ only finitely many have
$x\pm1$ with fewer than $l$ prime divisors, with $(n,x)=(4,5)$ the only possible
solution when $x\pm1$ is a prime power; the card
[[../library/factorials_binomials/naciri_2025_brocard_ramanujan_equation_free_integers_prime/_index|naciri_2025_brocard_ramanujan_equation_free_integers_prime]]
records the statements from the paper. None of these settles the question;
Naciri's theorem settles it for the two subfamilies and is an accepted partial
claim on
[[problems/factorials_binomials/E0398/claims/2025_08_15_naciri|its page]].

**Claims.** Three manuscripts earlier than November 2026 claim the conjecture,
and no review accepting any of them is known. Ahmad Sabihi's manuscript,
posted on ResearchGate as publication
313677604 in February 2017 and brought to the erdosproblems.com thread on 19
October 2025, claims a short elementary proof and a generalization; the curator
replied the same day that it is unpublished and that a proof by elementary case
analysis is unlikely, and Stijn Cambie reported on 17 November 2025 a concrete
error (at the top of its p. 14 the argument fails when the auxiliary quantity
$A$ is itself prime, with $n=32$, $A=17$ as an example) and an equation (4.28)
with far more solutions than the argument allows; the claim is recorded as
rejected on
[[problems/factorials_binomials/E0398/claims/2017_02_14_sabihi|its page]].
Salvador Cerdá's arXiv manuscript (arXiv:1504.06694, first posted 25 April 2015)
was withdrawn by its author twice, the last time on 2 March 2016 with the
comment that the solution contains a mistake; it is recorded as withdrawn on
[[problems/factorials_binomials/E0398/claims/2015_04_25_cerda|its page]].
Somnath Maiti's arXiv manuscript (arXiv:2004.09256, first posted 9 April 2020,
version 2 of 5 February 2026) derives necessary conditions on a solution,
writing $\sqrt{n!}=k+\epsilon$ with $0<\epsilon<1$ and noting that a solution
needs $n!=k(k+2)$, and concludes in its Theorem 2.15 that the problem has no
further solution because, in its words, the growth of $k$ is regular while that
of $\epsilon$ is uncertain and cannot match it. Version 1 claimed only that the
solutions are finite in number, which version 2 keeps as its Theorem 2.5. The
argument offered for Theorem 2.15 is a comparison of growth rates without an
estimate; the manuscript was never posted to erdosproblems.com and no review of
it is known. It is a pending claim on
[[problems/factorials_binomials/E0398/claims/2026_02_05_maiti|its page]].
K. Z.-U. Hotta's ResearchGate preprint *A complete solution of the
Brocard–Ramanujan equation via inter-universal Teichmüller theory* was
registered with DataCite on 8 November 2026
([10.13140/RG.2.2.13537.26720](https://doi.org/10.13140/RG.2.2.13537.26720))
and a second version on 5 December 2026
([10.13140/RG.2.2.23294.01609](https://doi.org/10.13140/RG.2.2.23294.01609)).
Its method is not that of his paper of 15 December 2026 below. Neither version
was read, and that earlier claim has no page of its own.

**The claims of December 2026.** On 12 December 2026 OpenAI's public
repository gained a Lean proof of the abc conjecture
([[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|card]]).
For this equation Overholt's implication from a weak form of the abc
conjecture gives finiteness [Ov93]; the Palomar registry lists a Lean proof of
that implication by S. Hrovat as entry `PALOMAR-2026-12-15-000011`,
registered on 15 December 2026. M. V. Prizmic's Zenodo record created on 12
December 2026 (19:51 UTC) holds a Lean statement, with no hypothesis, that
$n!+1$ is a square for only finitely many $n$
([[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|card]]).
It does not decide whether $4$, $5$ and $7$ are all of them, and it has no
claim page. On 15 December 2026 (UTC) the repository gained a Lean
development for Beal's conjecture
([[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|card]]),
which contains a height inequality for a single algebraic point
([[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|result page]]).
Applied to the consecutive integers $(x-1)/2$ and $(x+1)/2$, whose product is
$n!/4$, in both orders, it bounds a sum over the primes of $n!$ that grows
faster than the bound allows, so that $n$ is bounded and a finite computation
finishes. Five claims use this estimate.

- [[problems/factorials_binomials/E0398/claims/2026_12_15_berish|Berish]],
  15 December 2026: a note that at first assumed a different, dihedral
  comparison, with $n<10^7$; then a Lean development from the cyclic
  inequality, with $n<49{,}152$ and a Lean certificate below; then
  a second version of the note that adopts the cyclic argument
  ([[../library/factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|note]],
  [[../library/factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|Lean development]]).
  A port of the Lean development was registered in the Palomar registry on
  18 December as entry `PALOMAR-2026-12-18-000163`, which the registry
  records as checked by two kernels on 15 December.
- [[problems/factorials_binomials/E0398/claims/2026_12_15_tariolle|Tariolle]],
  15 December 2026: a Lean development with $n<10^6$ and a Lean certificate
  below, registered in the Palomar registry on 18 December as entry
  `PALOMAR-2026-12-18-000178`, which the registry records as checked by two
  kernels on 15 December; one outside party also reports a check
  ([[../library/factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|card]]).
- [[problems/factorials_binomials/E0398/claims/2026_12_15_hotta|Hotta]],
  15 December 2026: a paper proof with $n<8000$, and no Lean proof
  ([[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]]).
- [[problems/factorials_binomials/E0398/claims/2026_12_16_tavolieri|Tavolieri]]
  claims on 16 December 2026 that $|n!-m^k|>n$ for all $n\ge8$ and
  $m,k\ge2$, and gives the
  [[../library/factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/brocard_pairs|three pairs]].
  Palomar records a two-kernel check on 16 December and registration
  on 19 December as `PALOMAR-2026-12-19-000203`.
- [[problems/factorials_binomials/E0398/claims/2026_12_18_hartley|Hartley]],
  18 December 2026: credits Berish, Tariolle and Hotta and gives the result
  as
  [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|its Theorem A]],
  with residues needed only for $n\le7{,}981$. Its Lean tree states the
  theorem for all $n$, and by its README the proof there uses the cutoff
  $10^6$. Plasma AI accepted the Lean proof on the strength of the
  [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|offline replay]]
  of 21 December and the
  [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity/grade|graded statement review]]
  of 20 December. The review identifies `brocard_ramanujan` with the
  whole question. An earlier version of the tree
  imports Tariolle's theorem. On 20 December 2026 Palomar registered a
  revision later than the one replayed here. The statement is identical.

[[problems/factorials_binomials/E0398/claims/2026_12_15_goel|Goel's preprint]]
of 15 December 2026 takes another route, a twelfth-root construction over
$\mathbb Q(\sqrt3)$ with the cutoff $9.3\times10^7$
([[../library/factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|card]]).
Its input is a theorem of OpenAI's manuscript on the Erdős–Mollin–Walsh
conjecture, for which no Lean proof was found, and its own Lean development
proves the statement from three hypotheses: a corollary of that theorem and
of further results of the manuscript, whose derivation is outside Lean;
explicit bounds for Chebyshev's function; and the witnesses of its finite
computation. Palomar registered the reduction at commit `1ff9d32f` as
`PALOMAR-2026-12-19-000329` on 19 December. The check of 18 December
leaves all three hypotheses in place.

Minh Khoa Pham's manuscript *Spectral Height Bounds for Kummer
Shifts*, posted to Hexagon as
[2612.03202](https://hexagonmath.org/2612.03202) on 17 December 2026 from a
repository whose first commit is dated 15 December, states the three
solutions under results of that OpenAI manuscript. Mark Stander's
Hexagon manuscript [2612.02337](https://hexagonmath.org/2612.02337), first
posted on 15 December 2026 (11:46 UTC), states them under an assumed spectral
height inequality, by its abstract as read on 2026-12-18. Neither was read and
neither has a claim page. The registry search of 2026-12-19 found
no entry for Hotta's claim. The entries for Goel and Tavolieri were read
on 2026-12-20. None of the claims is refereed, the ones that use OpenAI's
development rest on Lean code that is itself unrefereed, and no proof among
them other than Hartley's Lean tree was built, replayed or checked here.

**Unassessed.** Search scope: erdosproblems.com with its discussion thread and
proof-claims list (the problem page again on 2026-12-18), the OEIS entry
A146968 and the sources named above, and, on
2026-12-18, arXiv, Zenodo and the public records of the claims of December
2026, and, on 2026-12-19, the Palomar registry. [Ov93]
is not held in the library, and the $10^{15}$ bound rests on the OEIS entry's
report of a program, not on a write-up. The formal-conjectures file is a
statement of the problem, not a proof. The erdosproblems.com proof-claims list
was empty, and the one claim in its discussion thread is recorded above.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/_index|cushing_2016_powerful_numbers_abc_conjecture]]
- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/lemma_4_3|cushing_2016_powerful_numbers_abc_conjecture / lemma_4_3]]
- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|openai_2026_abc_conjecture_lean]]
- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|openai_2026_abc_conjecture_lean / abc]]
- [[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|openai_2026_beals_conjecture_primes_order_three]]
- [[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/beal|openai_2026_beals_conjecture_primes_order_three / beal]]
- [[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|openai_2026_beals_conjecture_primes_order_three / cyclic_global]]
- [[../library/factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398]]
- [[../library/factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/brocard_indices|berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398 / brocard_indices]]
- [[../library/factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|berish_2026_proof_brocard_ramanujan_conjecture]]
- [[../library/factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|berish_2026_proof_brocard_ramanujan_conjecture / proposition_2]]
- [[../library/factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/theorem_1|berish_2026_proof_brocard_ramanujan_conjecture / theorem_1]]
- [[../library/factorials_binomials/erdos_1982_another_property_239_related_questions/_index|erdos_1982_another_property_239_related_questions]]
- [[../library/factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|goel_2026_brocards_1876_problem_solved_only_three_solutions_exist]]
- [[../library/factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_1|goel_2026_brocards_1876_problem_solved_only_three_solutions_exist / theorem_1_1]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_a]]
- [[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers]]
- [[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers / proposition_4_2]]
- [[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_1|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers / theorem_1_1]]
- [[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_6|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers / theorem_1_6]]
- [[../library/factorials_binomials/luca_2002_diophantine_equation_result_m/_index|luca_2002_diophantine_equation_result_m]]
- [[../library/factorials_binomials/luca_2002_diophantine_equation_result_m/proposition_1|luca_2002_diophantine_equation_result_m / proposition_1]]
- [[../library/factorials_binomials/naciri_2025_brocard_ramanujan_equation_free_integers_prime/_index|naciri_2025_brocard_ramanujan_equation_free_integers_prime]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|prizmic_2026_erdos_problem_373_abc_consequences_lean]]
- [[../library/factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398]]
- [[../library/factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/erdos_398|tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398 / erdos_398]]
- [[../library/factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/_index|tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4]]
- [[../library/factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/brocard_pairs|tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4 / brocard_pairs]]
- [[../library/factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/separation|tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4 / separation]]

<!-- END problem library links -->
