---
name: factorials_binomials
title: "Factorials and Binomial Coefficients"
desc: "Sources filed under Factorials and Binomial Coefficients, with cross-references to related work."
created: 2026-09-05T02:56:28Z
updated: 2026-12-22T06:38:41Z
---

# Factorials and Binomial Coefficients

[[_index|..]]

[[factorials_binomials/alexeev_2025_decomposing_factorial_into_large_factors/_index|alexeev_2025_decomposing_factorial_into_large_factors/]]: Determines the asymptotic of the largest threshold t(N) for writing N
factorial as a product of N factors, answering a question of Erdos and
Graham.

[[factorials_binomials/andrejic_2016_distinct_residues_factorials/_index|andrejic_2016_distinct_residues_factorials/]]: Links primes with all factorial residues distinct to Kurepa's left factorial
and verifies none exist below 10^11.

[[factorials_binomials/berend_1998_arithmetical_properties_middle_binomial_coefficients/_index|berend_1998_arithmetical_properties_middle_binomial_coefficients/]]: Shows the central binomial coefficients are dense in the p-adic integers for
odd p and weakly well-distributed modulo every odd prime.

[[factorials_binomials/bergman_2011_common_divisors_multinomial_coefficients/_index|bergman_2011_common_divisors_multinomial_coefficients/]]: Gives explicit lower bounds for the gcd of two binomial coefficients with
the same upper argument, but not for their largest common prime factor.

[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/]]: A Lean 4 development whose theorem Brocard.indices states that n! + 1 is a
square exactly for n = 4, 5 and 7, the Formal Conjectures form of Problem
398. It uses the cyclic height inequality of OpenAI's Lean development for
Beal's conjecture, vendored unmodified, and kernel-checked certificates for
n < 49,152. Read as text and not built here.

[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|berish_2026_proof_brocard_ramanujan_conjecture/]]: A note in two versions stating that n! + 1 is a square only for n = 4, 5
and 7. Version 2, the edition cited, deduces it from the cyclic height
inequality of OpenAI's Lean development for Beal's conjecture, a cutoff
n < 49,152 and a modular certificate; version 1 assumed a dihedral
comparison from OpenAI's manuscript and reached n < 10^7.

[[factorials_binomials/bhat_2010_remark_factorials_that_are_products_factorials/_index|bhat_2010_remark_factorials_that_are_products_factorials/]]: Improves the bound on how far the largest factor can sit below n when n
factorial equals a product of smaller factorials.

[[factorials_binomials/bloom_2025_integers_small_digits_multiple_bases/_index|bloom_2025_integers_small_digits_multiple_bases/]]: Shows that for large distinct coprime bases there are infinitely many
integers whose digits are almost all small in every base at once.

[[factorials_binomials/brindza_1991_diophantine_problems_involving_powers_factorials/_index|brindza_1991_diophantine_problems_involving_powers_factorials/]]: Proves that for each fixed r a sum of r distinct large factorials is never
powerful, and bounds every solution of (p-1)! + a^(p-1) = p^k by an absolute
constant.

[[factorials_binomials/bui_2023_power_savings_counting_solutions_polynomial_factorial/_index|bui_2023_power_savings_counting_solutions_polynomial_factorial/]]: Gives a power-saving bound C(P,s) N^{33/34} on the number of n in [N, 2N)
with s n! = P(x) for some integer x, for a fixed integer polynomial P of
degree at least 2 and a fixed nonzero integer s, improving Berend and
Osgood's o(N) and covering the Brocard-Ramanujan equation.

[[factorials_binomials/bui_2026_binomial_coefficients_divisors_avoiding_interval/_index|bui_2026_binomial_coefficients_divisors_avoiding_interval/]]: Resolves an Erdős-Graham question by finding binomial coefficients with no
divisor close to n, while proving such divisors exist once k is large.

[[factorials_binomials/corvaja_zannier_2010_integral_points_divisibility_between_values_polynomials_entire_curves_surfaces/_index|corvaja_zannier_2010_integral_points_divisibility_between_values_polynomials_entire_curves_surfaces/]]: Corvaja and Zannier prove that certain systems of divisibilities between
polynomial values, in general position, have solutions that are not
Zariski-dense, via integral points on blow-ups of the plane; the card records
why the method gives no case of Problem 699.

[[factorials_binomials/croot_et_al_2023_conjecture_graham_p_divisibility_central_binomial_coefficients/_index|croot_et_al_2023_conjecture_graham_p_divisibility_central_binomial_coefficients/]]: Proves that for any fixed sufficiently large distinct primes infinitely many
central binomial coefficients have small valuation at each of them, a
low-multiplicity weakening of Graham's coprime-to-105 question (Problem 376),
and records how far the method reaches toward Problem 699.

[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/_index|dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/]]: Tianyue Dai claims arbitrarily long blocks of factorial divisibilities,
with any fixed extra factor, using a result of Elias.

[[factorials_binomials/dusart_2010_estimates_some_functions_over_primes_without_r_h/_index|dusart_2010_estimates_some_functions_over_primes_without_r_h/]]: Records Dusart's explicit short interval containing a prime.

[[factorials_binomials/ecklund_1974_new_function_associated_prime_factors/_index|ecklund_1974_new_function_associated_prime_factors/]]: Studies g(k), the least n above k+1 whose binomial coefficient has all
prime factors above k, and bounds it between k^{1+c} and exp(k(1+o(1))).

[[factorials_binomials/ecklund_et_al_1978_prime_factorization_binomial_coefficients/_index|ecklund_et_al_1978_prime_factorization_binomial_coefficients/]]: Determines exactly when the prime-at-least-k part of a binomial coefficient
is smaller than its prime-below-k part; the card uses that split for the
range j ≤ 3i/2 of Problem 699.

[[factorials_binomials/ecklundjr_1969_prime_divisors_binomial_coefficient/_index|ecklundjr_1969_prime_divisors_binomial_coefficient/]]: Proves that n choose k for n at least twice k has a prime divisor at most
the larger of n over k and n over two, with the exception 7 choose 3.

[[factorials_binomials/elias_2026_erdos_problem_396/_index|elias_2026_erdos_problem_396/]]: A Conjectures.io result credited to Elias claims that every fixed
descending product divides a central binomial coefficient at some index.

[[factorials_binomials/erdos_1934_theorem_sylvester_schur/_index|erdos_1934_theorem_sylvester_schur/]]: Proves that every binomial coefficient (n choose k) with n at least 2k has
an individual prime divisor exceeding k, without supplying a prime shared
by two such coefficients.

[[factorials_binomials/erdos_1937_uber_diophantische_gleichungen_der_form_und/_index|erdos_1937_uber_diophantische_gleichungen_der_form_und/]]: Shows factorials are generally not sums or differences of two equal powers,
and that sums or differences of two factorials are rarely perfect powers.

[[factorials_binomials/erdos_1955_consecutive_integers/_index|erdos_1955_consecutive_integers/]]: Shows a block of about k over log k consecutive integers above k must
contain a prime factor exceeding k, and counts how many do.

[[factorials_binomials/erdos_1975_prime_factors/_index|erdos_1975_prime_factors/]]: Shows the central binomial coefficient is usually divisible by high powers
of small primes, yet can avoid any two given odd primes.

[[factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients/_index|erdos_1978_number_theoretic_problems_binomial_coefficients/]]: Poses problems on greatest common divisors and prime factors of pairs of
binomial coefficients, and introduces the function f(n) with elementary
bounds.

[[factorials_binomials/erdos_1982_another_property_239_related_questions/_index|erdos_1982_another_property_239_related_questions/]]: Studies factorings of n factorial into increasing factors above n and bounds
the least possible largest factor between two n plus constants times n over
log n.

[[factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/_index|erdos_1982_miscellaneous_problems_number_theory/]]: Bounds the number of distinct prime exponents in n factorial, studies
factorings of n factorial, and collects additive and prime-factor problems.

[[factorials_binomials/erdos_1988_prime_factors_binomial_coefficients_related_problems/_index|erdos_1988_prime_factors_binomial_coefficients_related_problems/]]: Proves that a bounded sequence with the consecutive-integer property must be
a permutation of 1 to k, and classifies the permutations that occur.

[[factorials_binomials/erdos_1993_estimates_least_prime_factor_binomial_coefficient/_index|erdos_1993_estimates_least_prime_factor_binomial_coefficient/]]: Estimates the least prime factor of N choose k, proving that the least N
above k plus 1 for which every prime factor exceeds k is larger than a
constant times k squared over log k. Defines the deficiency of such a
binomial coefficient, lists the 17 known with deficiency above one, and
conjectures that the least prime factor is at most max(N/k, 29).

[[factorials_binomials/erdos_1996_number_divisors/_index|erdos_1996_number_divisors/]]: Gives an asymptotic expansion for the divisor count of n factorial and
determines the limit points of the ratio of successive such counts.

[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/]]: States that n! + 1 = m^2 only for n = 4, 5, 7, with explicit cutoffs for
powerful values of n! +- 1 and 2^n +- 1, deduced from a theorem of OpenAI's
unrefereed manuscript on the Erdos-Mollin-Walsh conjecture. Its Lean proof
takes a corollary of that theorem, Chebyshev bounds and witnesses for the
finite check as hypotheses.

[[factorials_binomials/granville_1996_explicit_bounds_exponential_sums_scarcity_squarefree/_index|granville_1996_explicit_bounds_exponential_sums_scarcity_squarefree/]]: Proves the central binomial coefficient is never squarefree for n>4, and
that squarefree binomial coefficients sit near the row edges.

[[factorials_binomials/granville_1997_arithmetic_properties_binomial_coefficients_i/_index|granville_1997_arithmetic_properties_binomial_coefficients_i/]]: Kummer and Lucas carry criteria, Granville's prime-power congruence, and
their reduction of Problem 699 to simultaneous base-p carry conditions.

[[factorials_binomials/grebennikov_2024_sequence/_index|grebennikov_2024_sequence/]]: Shows the factorials 1!,2!,... produce at least (sqrt 2+o(1))sqrt p distinct
residues mod p, and that seven factorials cover every nonzero class.

[[factorials_binomials/guillabert_2026_crx_erdos_373/_index|guillabert_2026_crx_erdos_373/]]: Max Guillabert's Lean proof uses OpenAI's abc theorem in its constant
form to show that $n!=a_1!\cdots a_k!$ has only finitely many solutions
with $n-1>a_1\ge\cdots\ge a_k\ge2$.

[[factorials_binomials/habsieger_2019_explicit_bounds_diophantine_equation/_index|habsieger_2019_explicit_bounds_diophantine_equation/]]: Gives explicit bounds on nontrivial solutions of A!B!=C! and shows that
(6,7,10) is the only one with B below 10^3000.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/]]: States that n! + 1 is a square only for n = 4, 5, 7, lists the factorials
that are products of two or of three consecutive integers, and states that
the least spread f(n) of Problem 393 is n - O(log n) with n - f(n)
unbounded; deduced from a height inequality in OpenAI's Lean development for
Beal's conjecture. All 18 Lean targets passed an offline replay.
Four graded reviews cover the statements of 13 targets.

[[factorials_binomials/heier_levin_2025_schmidt_nochka_theorem_closed_subschemes_subgeneral_position/_index|heier_levin_2025_schmidt_nochka_theorem_closed_subschemes_subgeneral_position/]]: Weighted Diophantine approximation for closed subschemes in subgeneral
position, with an account of why it proves no case of Problem 699.

[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/]]: States that n! + 1 = m^2 only for n = 4, 5, 7, that |n! - m^k| > n for all
n >= 8 and m, k >= 2, and results on triangular factorials, superfactorials
and n! + a^2 = y^2, deduced on paper from a cyclic height inequality taken
from OpenAI's Lean development for Beal's conjecture. It has no Lean proof.

[[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/_index|kearney_2026_how_close_can_the_factors_of_a_factorial_be/]]: Kearney claims $f(n)\sim n$ via abc. The accompanying Lean proof covers
divergence and the finiteness of width one.

[[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|kearney_2026_radicals_gaps_and_consecutive_products/]]: Kearney claims bounds on powerful parts of consecutive integers and
their product, separation from powerful numbers, and a logarithmic
bound on the deficit in factorial width.

[[factorials_binomials/klurman_2017_distribution_factorials_modulo/_index|klurman_2017_distribution_factorials_modulo/]]: Proves the factorials in a short interval occupy at least the square root of
1.5N residue classes mod p, beating the trivial square-root bound.

[[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|kosters_2026_formal_conjectures_proofs/]]: A Lean 4 repository whose library FormalConjecturesProofs states the
formal-conjectures form of Problem 393, that the least spread f(n) tends to
infinity, under a hypothesis copying the statement of OpenAI's explicit abc
bound; a bridge file fills the hypothesis from OpenAI's statement-only
challenge file, whose proof is sorry. Read at one commit, not built here.

[[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/_index|land_2026_carry_counting_approach_erdos_problem_727/]]: Johan Land proves that infinitely many positive integers $n$ satisfy
$((n+3)!)^2\mid(2n)!$, giving the cases $k=3$ and $k=2$ of Erdős Problem
727.

[[factorials_binomials/li_2026_erdos_problem_684_at_density_one/_index|li_2026_erdos_problem_684_at_density_one/]]: Determines, for almost all n, when the small-prime part of a binomial
coefficient first exceeds a power of n, with Gaussian fluctuations.

[[factorials_binomials/li_2026_prime_power_rarefaction_density_one_lower/_index|li_2026_prime_power_rarefaction_density_one_lower/]]: Proves that the factorial-excess function is at least (3(k-1)/log 12 - eps)
log n for almost all n, with a pointwise upper bound of (k-1) log_2 n +
log_2 log n + O_k(1).

[[factorials_binomials/li_2026_resolution_erdos_problem_731_under_dyadic/_index|li_2026_resolution_erdos_problem_731_under_dyadic/]]: Pins down the density-tight scale for the least non-divisor of the central
binomial coefficient and rules out any dyadically regular equivalent.

[[factorials_binomials/luca_2002_diophantine_equation_result_m/_index|luca_2002_diophantine_equation_result_m/]]: Shows that the ABC conjecture implies that P(x) = n! has only finitely many
integer solutions (x, n) with n > 0 for every integer polynomial P of degree
at least 2.

[[factorials_binomials/mahajan_2026_suranyi_conjecture/_index|mahajan_2026_suranyi_conjecture/]]: Mahajan's Lean development claims that $6!\,7!=10!$ is the only nontrivial
product of two factorials equal to a factorial.

[[factorials_binomials/matomaki_2022_singmaster_s_conjecture_interior_pascal_s/_index|matomaki_2022_singmaster_s_conjecture_interior_pascal_s/]]: Proves Singmaster's conjecture in the interior of Pascal's triangle: for
large t at most four binomial coefficients in that region equal t.

[[factorials_binomials/mausberg_2026_thirteen_layer_lower_bound_erdos_problem/_index|mausberg_2026_thirteen_layer_lower_bound_erdos_problem/]]: Proves an unconditional lower bound of about 0.15516 for the liminf of
(f(n)-2n) divided by n over log n in Erdos problem 390.

[[factorials_binomials/naciri_2025_brocard_ramanujan_equation_free_integers_prime/_index|naciri_2025_brocard_ramanujan_equation_free_integers_prime/]]: Proves n!+1=x^2 has finitely many solutions when x±1 is k-free or has few
prime factors, and lists them for 7-free and prime-power cases.

[[factorials_binomials/pomerance_2015_divisors_middle_binomial_coefficient/_index|pomerance_2015_divisors_middle_binomial_coefficient/]]: Shows n+k divides the central binomial coefficient for almost all n when k
is positive, and studies the shifted divisibility densities.

[[factorials_binomials/pomerance_2026_remarks_middle_binomial_coefficient/_index|pomerance_2026_remarks_middle_binomial_coefficient/]]: Shows that for almost all m the product (m+1)...(m+k) divides C(2m,m) for
all k up to 0.72 log m, and C(m+k,k) divides it much further.

[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|prizmic_2026_erdos_problem_373_abc_consequences_lean/]]: M. V. Prizmic's Lean 4 proofs of 12 December 2026 claim finiteness for the
factorial equation of Problem 373 and bounds on powerful parts in Problems
367(i) and 935(i), (iii), all from OpenAI's Lean abc theorem. Read as text
and not built here.

[[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|prizmic_2026_erdos_problem_393_unconditionally_lean_4/]]: A Lean 4 repository by M. V. Prizmic, one commit dated 12 December 2026, that
states with no hypothesis that the least spread f(n) of Problem 393 tends to
infinity, in the Formal Conjectures form, by applying D. Veljjanoski's Lean
proof of Luca's abc implication to OpenAI's Lean abc theorem. Read as text at
that commit and not built here.

[[factorials_binomials/rousseau_et_al_2024_divisibility_polynomials_degeneracy_integral_points/_index|rousseau_et_al_2024_divisibility_polynomials_degeneracy_integral_points/]]: Ru–Vojta degeneracy results for polynomial divisibility and their possible
use in geometrizing the simultaneous divisibilities arising in Problem 699.

[[factorials_binomials/sander_1992_prime_power_divisors_binomial_coefficients/_index|sander_1992_prime_power_divisors_binomial_coefficients/]]: Shows that binomial coefficients with argument near the middle are divisible
by the a-th power of some large prime, answering questions of Erdős and
Graham.

[[factorials_binomials/schinzel_1958_sur_un_probleme_de_p_erdos/_index|schinzel_1958_sur_un_probleme_de_p_erdos/]]: Answers negatively Erdos's question whether some n-i with 0<=i<k always
divides n choose k for n>=2k, by the counterexample k=15, n=99215.

[[factorials_binomials/shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients/_index|shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients/]]: Source record and research digest.

[[factorials_binomials/sorenson_2020_algorithm_estimates_erdos_selfridge_function/_index|sorenson_2020_algorithm_estimates_erdos_selfridge_function/]]: Gives an algorithm computing the Erdos-Selfridge function g(k), used for
all k up to 375, proves estimates for its approximation M_k/R_k, and,
under a uniform distribution heuristic, estimates g(k) and the running time.

[[factorials_binomials/sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/_index|sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/]]: Informal writeup of an AI-produced Lean proof giving a logarithmic gap
window for the factorial divisibility a!b! dividing n!(a+b-n)!.

[[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/]]: A Lean 4 development that states, with no hypothesis, that n! + 1 is a
square only for n = 4, 5, 7, in the words of the formal-conjectures
statement of Problem 398; a height inequality from OpenAI's Lean development
for Beal's conjecture gives n < 10^6 and a kernel-checked certificate clears
8 <= n < 10^6. Read at one commit and not built here.

[[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/_index|tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/]]: Chris Tavolieri claims that no perfect power lies within $n$ of $n!$ for
$n\ge8$, and lists the three Brocard pairs in Lean.

[[factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/_index|tresmontant_2026_independent_proof_part_b_problem_700/]]: Tresmontant claims an elementary construction of infinitely many composite
integers for which the minimum gcd exceeds the square root.

[[factorials_binomials/trudgian_2013_there_are_no_socialist_primes_less/_index|trudgian_2013_there_are_no_socialist_primes_less/]]: Reports computations, by Harvey and by Oliveira e Silva, showing that no
prime p between 5 and 10^9 has 2!,...,(p-1)! all distinct modulo p.

[[factorials_binomials/ukniusanqian_alt_2026_erdos_problem_700_part_b/_index|ukniusanqian_alt_2026_erdos_problem_700_part_b/]]: A Lean development adapts Tresmontant's three-prime argument for the
square-root question.

[[factorials_binomials/van_doorn_rocca_2026_binomial_coefficients_sharing_large_prime_divisor/_index|van_doorn_rocca_2026_binomial_coefficients_sharing_large_prime_divisor/]]: Proves that only finitely many triples with i at least 4 fail to have a
common prime divisor strictly larger than i, while leaving i = 3 open.

[[factorials_binomials/van_doorn_rocca_2026_partial_progress_erdos_problem_699/_index|van_doorn_rocca_2026_partial_progress_erdos_problem_699/]]: Proves that Problem 699 has no counterexamples for i = 1, 2 or i at least
1476, and only finitely many possible counterexamples for fixed i at least 4.

[[factorials_binomials/velammal_1995_is_binomial_coefficient_squarefree/_index|velammal_1995_is_binomial_coefficient_squarefree/]]: Proves the Erdos conjecture that the central binomial coefficient is never
squarefree for every n greater than four.

[[factorials_binomials/wang_2026_proposed_solution_erdos_problem_390/_index|wang_2026_proposed_solution_erdos_problem_390/]]: Claims the exact asymptotic constant for the least largest factor in writing
n! as a product of distinct integers above n.

[[factorials_binomials/white_claude_2026_how_small_can_gcd_get/_index|white_claude_2026_how_small_can_gcd_get/]]: White and Claude claim an exact formula for the minimum gcd at products
of three close primes, giving infinitely many values above the square root.

[[factorials_binomials/xiao_2024_greatest_common_divisors_polynomials_almost_units_applications_linear_recurrence_sequences/_index|xiao_2024_greatest_common_divisors_polynomials_almost_units_applications_linear_recurrence_sequences/]]: GCD bounds for polynomial values at almost-unit points and the extra
coordinate-height hypotheses needed to apply them to Problem 699.

[[factorials_binomials/yasufuku_2026_gcd_inequalities_arising_from_codimension_2_blowups/_index|yasufuku_2026_gcd_inequalities_arising_from_codimension_2_blowups/]]: Unconditional GCD inequalities from codimension-two blowups and the precise
hypotheses and penalty terms relevant to Problem 699 at index 3.

***

<!-- BEGIN library subjects -->

This folder holds sources whose primary subject is
[[../wiki/problems/factorials_binomials/_index|Factorials and Binomial Coefficients]].

## Sources with other primary subjects

Explicit links to this subject's problems support these cross-references.

- [[arithmetic_functions/erdos_1979_unconventional_problems_number_theory/_index|erdos_1979_unconventional_problems_number_theory]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/_index|cushing_2016_powerful_numbers_abc_conjecture]]
  - [[../wiki/problems/factorials_binomials/E0398/_index|E0398]]
- [[diophantine_problems/erdos_1976_problems_results_number_theoretic_properties_consecutive/_index|erdos_1976_problems_results_number_theoretic_properties_consecutive]]
  - [[../wiki/problems/factorials_binomials/E0373/_index|E0373]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[diophantine_problems/luca_2014_squares_factorials_products_factorials/_index|luca_2014_squares_factorials_products_factorials]]
  - [[../wiki/problems/factorials_binomials/E0373/_index|E0373]]
- [[diophantine_problems/openai_2026_abc_conjecture_lean/_index|openai_2026_abc_conjecture_lean]]
  - [[../wiki/problems/factorials_binomials/E0373/_index|E0373]]
  - [[../wiki/problems/factorials_binomials/E0393/_index|E0393]]
  - [[../wiki/problems/factorials_binomials/E0398/_index|E0398]]
- [[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|openai_2026_beals_conjecture_primes_order_three]]
  - [[../wiki/problems/factorials_binomials/E0393/_index|E0393]]
  - [[../wiki/problems/factorials_binomials/E0398/_index|E0398]]
- [[diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/_index|ulas_2013_note_erdos_straus_erdos_graham]]
  - [[../wiki/problems/factorials_binomials/E0396/_index|E0396]]
- [[distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/_index|feng_2026_semi_autonomous_mathematics_discovery_gemini_case]]
  - [[../wiki/problems/factorials_binomials/E0397/_index|E0397]]
- [[extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
  - [[../wiki/problems/factorials_binomials/E0373/_index|E0373]]
- [[integer_sequences/friedlander_lagarias_1987_short_intervals_smooth_integers/_index|friedlander_lagarias_1987_short_intervals_smooth_integers]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[integer_sequences/granville_2008_smooth_numbers_computational_number_theory/_index|granville_2008_smooth_numbers_computational_number_theory]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[number_theory/alexeev_2026_short_proofs_combinatorics_number_theory/_index|alexeev_2026_short_proofs_combinatorics_number_theory]]
  - [[../wiki/problems/factorials_binomials/E0684/_index|E0684]]
- [[number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
  - [[../wiki/problems/factorials_binomials/E0384/_index|E0384]]
  - [[../wiki/problems/factorials_binomials/E0390/_index|E0390]]
  - [[../wiki/problems/factorials_binomials/E0397/_index|E0397]]
  - [[../wiki/problems/factorials_binomials/E0398/_index|E0398]]
  - [[../wiki/problems/factorials_binomials/E0399/_index|E0399]]
  - [[../wiki/problems/factorials_binomials/E0401/_index|E0401]]
  - [[../wiki/problems/factorials_binomials/E0403/_index|E0403]]
  - [[../wiki/problems/factorials_binomials/E0405/_index|E0405]]
  - [[../wiki/problems/factorials_binomials/E0419/_index|E0419]]
- [[number_theory/guy_1991_western_number_theory_problems/_index|guy_1991_western_number_theory_problems]]
  - [[../wiki/problems/factorials_binomials/E1093/_index|E1093]]
  - [[../wiki/problems/factorials_binomials/E1095/_index|E1095]]
- [[number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]
  - [[../wiki/problems/factorials_binomials/E0175/_index|E0175]]
  - [[../wiki/problems/factorials_binomials/E0373/_index|E0373]]
  - [[../wiki/problems/factorials_binomials/E0376/_index|E0376]]
  - [[../wiki/problems/factorials_binomials/E0377/_index|E0377]]
  - [[../wiki/problems/factorials_binomials/E0384/_index|E0384]]
  - [[../wiki/problems/factorials_binomials/E0387/_index|E0387]]
  - [[../wiki/problems/factorials_binomials/E0391/_index|E0391]]
  - [[../wiki/problems/factorials_binomials/E0399/_index|E0399]]
  - [[../wiki/problems/factorials_binomials/E0478/_index|E0478]]
  - [[../wiki/problems/factorials_binomials/E0699/_index|E0699]]
  - [[../wiki/problems/factorials_binomials/E1094/_index|E1094]]
- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
  - [[../wiki/problems/factorials_binomials/E0683/_index|E0683]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[primes/baker_2001_difference_between_consecutive_primes/_index|baker_2001_difference_between_consecutive_primes]]
  - [[../wiki/problems/factorials_binomials/E0683/_index|E0683]]
- [[primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/_index|carneiro_et_al_2017_fourier_optimization_prime_gaps]]
  - [[../wiki/problems/factorials_binomials/E0683/_index|E0683]]
- [[primes/erdos_1976_problems_results_consecutive_integers/_index|erdos_1976_problems_results_consecutive_integers]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[primes/johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem/_index|johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem]]
  - [[../wiki/problems/factorials_binomials/E0699/_index|E0699]]
- [[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|mccorvie_2026_lean_formalization_masullo_music_primes]]
  - [[../wiki/problems/factorials_binomials/E0478/_index|E0478]]
- [[primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/_index|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]
- [[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|younis_2024_asymptotics_smooth_numbers_short_intervals]]
  - [[../wiki/problems/factorials_binomials/E0685/_index|E0685]]

<!-- END library subjects -->
