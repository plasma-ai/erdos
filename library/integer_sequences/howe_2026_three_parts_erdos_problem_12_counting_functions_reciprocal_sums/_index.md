---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums
desc: |
  Proves that one absolute constant bounds the reciprocal sum of every set in
  which no element divides the sum of two distinct larger elements, by sieve
  bounds for prime fibers under inherited congruence guards and a random
  prime-factor prefix model, and checks it with a Lean proof.
license: reserved
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

# integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums

[[integer_sequences/_index|..]]

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_3_1|lemma_3_1]]: States an l^q restriction estimate, q > 2, for exponential sums of
sequences supported on integers up to N free of the primes of a set P below
z, at a delta-separated set of frequencies, uniform in P.

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1|lemma_4_1]]: States that if E in [X,2X) and T in [Y,2Y) are D-rough subsets of one
set with property P, with Y/X = K between 16 and D^{c_0}, then their
normalized densities u and v satisfy sqrt(u) v << K^{-1/8}.

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_1|lemma_5_1]]: States that every set of primes with property P has reciprocal sum
bounded by one absolute constant.

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|lemma_5_2]]: States that a set of primes above Y with property P, avoiding one class of
each opposite pair of nonzero residues modulo k odd guard primes of product
M with Y >= M^{A_0}, has reciprocal sum at most C 2^{-k}(1+k)/log(2Y).

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_6_2|lemma_6_2]]: States that for prefix products h before g on one path with nonempty
fibers and P^+(g) above the least prime p_h of the fiber of h, the fiber of
g meets one class of each opposite pair modulo p_h, and the p_h are
distinct.

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|proposition_7_3]]: States that every odd primitive set with property P has reciprocal sum
bounded by one absolute constant.

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|theorem_1_3]]: States that there is an absolute constant C such that every set A of
positive integers with property P has sum of 1/a over A at most C, for
finite and infinite sets alike.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts of
Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.), supplied with the Conjectures.io record of their Lean
proof of the third part of Erdős Problem 12. The edition read is that PDF;
labels and pages below are its own.

Property P here is the reading with three distinct elements: no pairwise
distinct $a,b,c$ with $a<b$, $a<c$ and $a\mid b+c$ (p. 1). Theorem 1.3 (p. 1)
gives an absolute constant $C$ with $H(A)=\sum_{a\in A}1/a\le C$ for every set
$A\subseteq\mathbb N$ with property P, finite or infinite, so the third
question has the answer yes in Erdős and Sárközy's stronger uniform form.
Theorems 1.1 and 1.2 (p. 1), the answers yes and no to the first two
questions, are credited to the AlphaProof Nexus work of Tsoukalas, Kovsharov,
Shirobokov et al., and Section 2 (pp. 2–4) is an attributed exposition of its
released Lean constructions, through a congruence-separation lemma (Lemma 2.1).

The proof of Theorem 1.3 runs as follows. Section 3 proves a restriction
estimate for sifted integers (Lemma 3.1), which the introduction calls a
special case of Bera and Viswanadham's, and lower bounds for the sieve masses
(Lemma 3.2). Section 4 turns it into an incompatibility between separated
blocks of rough elements of one property-P set (Lemma 4.1). Section 5 bounds
the reciprocal sum of a set of primes with property P (Lemma 5.1), and of one
whose residues avoid one class of each opposite pair modulo $k$ guard primes,
by $O(2^{-k}(1+k)/\log Y)$ above a scale $Y$ (Lemma 5.2), using also
Brun–Titchmarsh and the analytic large sieve. Section 6 decomposes an odd
primitive set into prime fibers by largest prime factor and weights them by a
random model of prime-factor prefixes with geometric multiplicities (Lemma
6.1), in which earlier fibers supply guards for later ones (Lemma 6.2).
Section 7 activates the guards by an adapted schedule whose stages cost
$O(2^{-k}(1+k))$ in expectation (Lemmas 7.1 and 7.2), giving a uniform bound
for odd primitive sets (Proposition 7.3), and Section 8 (p. 13) reduces every
property-P set to that case. Section 9 (pp. 13–15) gives a finite form of
Section 7 with explicit expected budgets. Section 10 (pp. 15–16) describes a
companion Lean file, `Erdos12AllParts.lean`, proving all three parts on Lean
v4.35.0-rc2 with the AlphaProof Nexus files adapted; the file Conjectures.io
accepted proves the third part alone.

The introduction credits the Mertens prefix weights to Alexeev et al.
(arXiv:2605.00301) and the reduction to odd primitive sets, restricted
reciprocal-sum estimates and the problem of controlling accumulated congruence
restrictions to Plasma AI's research notes,
[[../wiki/research/leads/property_p_sieve_multiplicity/_index|the composite-modulus sieve lead]].
The acknowledgments (p. 16) say that ChatGPT and Codex, developed by OpenAI,
assisted with the mathematical development of the reciprocal-sum argument,
checking calculations, literature searches, source integration and manuscript
preparation, and that the four authors keep responsibility for the argument.
The claim is recorded on its claim page,
[[../wiki/problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]],
and the Lean file's kernel replay on
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0012_86e606de|its receipt]].

Source:
<https://conjectures.io/v1/results/86e606de-af9d-4668-b5a8-ea0fed19a8ef/pdfs/75748618-af91-4d7e-888e-58703f094ee4>.
No notice is printed on the file. It was supplied to Conjectures.io with the
record, whose terms of service (<https://conjectures.io/terms>, read 2026-10-14
for the
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io card]])
leave ownership with the submitter and license the material to Conjectures.io
alone; the term is reserved.

## Results

- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|Theorem 1.3]]
  (p. 1), with its proof in Section 8 (p. 13): one absolute constant bounds
  the reciprocal sum of every set with property P.
- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_3_1|Lemma 3.1]]
  (pp. 4–5): a restriction estimate for sequences supported on sifted
  integers, uniform in the sifting set.
- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1|Lemma 4.1]]
  (pp. 6–8): two separated dyadic blocks of rough elements of one property-P
  set cannot both be dense.
- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_1|Lemma 5.1]]
  (p. 8): a set of primes with property P has bounded reciprocal sum.
- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|Lemma 5.2]]
  (pp. 8–10): the reciprocal sum of a set of primes with property P under
  $k$ opposite-class guards.
- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_6_2|Lemma 6.2]]
  (p. 11), with Lemma 6.1 (p. 10): earlier fibers on a prefix path supply
  distinct guards for later ones.
- [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|Proposition 7.3]]
  (pp. 12–13), with Lemmas 7.1 and 7.2 (p. 12): odd primitive sets with
  property P have uniformly bounded reciprocal sum.

**Read status.** Claims checked for the results above, read clause by clause on
the print; the proofs were read but not checked line by line. Theorem 1.3 is
also the content of the Lean file, whose kernel replay the receipt above
records.

**Bears on.** [[../wiki/problems/integer_sequences/E0012/_index|#12]]: Theorem
1.3 answers the third question yes, in the uniform form; Theorems 1.1 and 1.2
restate the first two answers with attribution.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
