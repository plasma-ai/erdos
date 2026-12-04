---
name: additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem
desc: |
  Proves that the union of the dyadic blocks (2^(k-1), 2^k] with k even has no
  enumeration free of monotone 3-term arithmetic progressions, so the dyadic
  partition of the positive integers does not answer Problem 197 yes.
license: reserved
created: 2026-12-04T04:08:08Z
updated: 2026-12-04T04:08:08Z
---

# additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21|theorem_21]]: The dyadic candidate for Problem 197 fails: the union of the blocks
(2^(k-1), 2^k] with k even has no enumeration of order type omega free of
monotone 3-term arithmetic progressions, by a reduction to one block and a
hand proof on M divisible by 8.

***

William Kasel, Structural rigidity in the Erdős–Graham two-set permutation
problem. arXiv:2609.02939 (2026).

Davis, Entringer, Graham and Simmons split the positive integers into three
sets, each with an enumeration free of monotone 3-term arithmetic
progressions, and asked whether two sets suffice (p. 1). The paper studies the
dyadic candidate S_A, the union of the blocks (2^(k-1), 2^k] with k even, and
its complement S_B. Theorem 21 proves that S_A has no such enumeration, so the
dyadic partition does not answer the question yes (p. 10; stated on p. 2 as
the Main Theorem). The proof has two steps. Theorem 16 (p. 8) reduces the
question to a finite ordering problem on one block (M, 2M]: no monotone
3-term progression inside the block, and fifteen precedence conditions forced
by the values 15 and 16; if it has no solution for infinitely many
M = 2^(2t-1), then S_A has no such enumeration. Theorem 22 (p. 10, proved on
pp. 10--14) shows that three of the fifteen conditions already have no
solution for every M divisible by 8 with M >= 16, which covers every
M = 2^(2t-1) with t >= 4. The paper also proves general restrictions on such
enumerations (Section 3) and that S_A cannot place all large blocks as
contiguous runs (Theorem 14, which relies on a solver check), and says none of
them is used in the proof of Theorem 21 (p. 3). It records Problem 197 as open
(abstract; Remark 30, p. 14).

The paper says that SAT solvers found the reduction and the three conditions,
that the proof of Theorem 21 rests on no solver verdict, and that three
checking layers written for it executed the proof of Theorem 22 step by step
at finitely many values of M up to 1024, an audit of the writing and not a
substitute for the proof (Remark 29 and Section 7, p. 14). Its acknowledgments
say that the language model Claude (Anthropic) was used for proof auditing,
code assistance and editorial revision, and that the author takes full
responsibility for the contents (p. 15). The scripts, solver logs and two DRAT
certificates are in the repository Wkasel/erdos197, at the tag arxiv-v1 that
Section 7 names; the tag of its release v1.0, of 25 August 2026, holds an
earlier draft with the same main theorem.

The copy read for this card is arXiv:2609.02939v1 (31 August 2026, 21 pp.;
dated August 2026 in its header), a preprint with one arXiv version on
2026-12-04. Read status: claims checked for Theorems 16, 21 and 22 and
Remark 3 (pp. 2, 4--5, 8 and 10, text layer); the proof of Theorem 16 (p. 8)
was read, and the proof of Theorem 22 (Section 6, pp. 10--14) was not. Result
page:
[[additive_combinatorics/kasel_2026_structural_rigidity_erdos_graham_two_set_permutation_problem/theorem_21|theorem_21]].
The arXiv record names arXiv's non-exclusive distribution license
(arXiv:2609.02939, read 2026-12-04), every other right reserved.

Source: <https://arxiv.org/abs/2609.02939v1>.

**Bears on.** [[../wiki/problems/additive_combinatorics/E0197/_index|#197]]:
Theorem 21 proves that the dyadic partition does not witness the answer yes;
it says nothing about other partitions, and the paper records the problem as
open.

**Results.**

- Theorem 21: S_A, the union of the blocks (2^(k-1), 2^k] with k >= 2 even,
  has no enumeration of order type omega free of monotone 3-term arithmetic
  progressions.
- Theorem 16: if the ordering problem on (M, 2M] has no solution for
  infinitely many M = 2^(2t-1) with t >= 4, then S_A has no such enumeration.
- Theorem 22: for every M divisible by 8 with M >= 16, no ordering of
  (M, 2M] without monotone 3-term progressions meets the three conditions
  2M-5 before M+5, 2M-3 before M+6 and 2M-10 before M+3.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
