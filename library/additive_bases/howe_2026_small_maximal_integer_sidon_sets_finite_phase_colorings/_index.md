---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings
desc: |
  Constructs, for every large N, a maximal Sidon set in {1,...,N} with
  O(N^{1/3}) elements, by a quadratic Sidon seed with periodically labeled
  anchors, and checks the bound with a Lean proof.
license: reserved
created: 2026-11-17T16:27:05Z
updated: 2026-11-29T03:40:14Z
---

# additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings

[[additive_bases/_index|..]]

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/evidence/_index|evidence/]]: Retains GitHub's public event records of 3 November 2026 for the branch
that first held the Lean proof, the records that date the claim, as a copy
of a third-party file.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_6_1|lemma_6_1]]: States that for odd primes p and r and H < r, the quadratic seed together
with the anchors A_0,...,A_H built on a Sidon ruler is a Sidon set for every
choice of the anchors' labels.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_8_2|lemma_8_2]]: States that under the parameter conditions (8.1) some maximal Sidon subset
of [0,N) containing the seed and anchors has at most 14p elements.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_1_2|proposition_1_2]]: States that every maximal Sidon set in {1,...,N} has at least (N/3)^{1/3}
elements.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2|proposition_4_2]]: States that covering alphabets exist, finite sets of translates whose sums
with the differences of the quadratic seed cover every nonmultiple of p in
a long interval for every odd prime p, and that their pair sums can be
separated by any prescribed amount.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|proposition_5_1]]: States that there are two covering alphabets and a modulus K such that for
every integer p one of them, suitably shifted, has label residues modulo K
whose pair sums determine the pair and which are sum-free.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|proposition_7_1]]: States that for a covering alphabet and modulus K there is a period R and a
word of labels such that the periodic labeling makes some anchor in every
admissible window of R consecutive anchors represent each nonmultiple of p
as an anchor plus a seed difference.

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|theorem_1_1]]: States that there are absolute constants C > 0 and N_0 such that for every
N at least N_0 some maximal Sidon set in {1,...,N} has at most C N^{1/3}
elements.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.), supplied with the Conjectures.io record of their Lean proof of Erdős
Problem 156. The edition read is that PDF; labels and pages below are its own.

Theorem 1.1 (p. 1) gives absolute constants $C$ and $N_0$ such that every
$\{1,\ldots,N\}$ with $N\ge N_0$ contains a maximal Sidon set of at most
$CN^{1/3}$ elements, improving Ruzsa's $O((N\log N)^{1/3})$; with the counting
bound of Proposition 1.2 (p. 1) the least size of a maximal Sidon set is of
order $N^{1/3}$. Sidon sets here count diagonal sums $2a$, and maximality is
under inclusion. The construction works in $[0,N)$ with a prime
$p\asymp N^{1/3}$. The quadratic seed
$C_p=\{t+2p\langle t^2\rangle_p:0\le t<p\}$ is Sidon (Lemma 3.1) and its
differences represent prescribed integers exactly up to two carries
(Lemma 3.2). Section 2 bounds the sign patterns of affine forms through the
Sauer–Shelah lemma (Lemmas 2.1 and 2.2) and turns a polynomial bound on a family
of choice matrices into one word meeting all of them (Lemma 2.3). With these,
Proposition 4.2 fixes a finite covering alphabet of translates, independent of
$p$; Proposition 5.1 picks one of two such alphabets whose labels are Sidon and
sum-free modulo a fixed $K$ for every $p$, so that anchors on a Sidon ruler with
any labels keep the seed Sidon (Lemma 6.1); and Proposition 7.1 gives one
periodic word of labels that covers every local window. The seed with its
anchors then blocks every point outside two intervals of length $O(p^2)$ and the
multiples of $p$ (Lemma 8.1), so a maximal completion has at most $14p$ elements
(Lemma 8.2). Section 9 chooses $p$ and a second prime $r$ by Bertrand's
postulate, giving $C=28L_*$ for an absolute $L_*$; no prime in an arithmetic
progression is needed, and the constants are existential (Remark 9.1).

Appendix A (pp. 10–11) describes the Lean certificate, a single file proving the
formal-conjectures statement of the problem, and maps the sections to its
declarations. It records an earlier 3,725-line version compiled on Lean
v4.35.0-rc2; the file Conjectures.io accepted has 3,727 lines. The
acknowledgments (p. 11) say OpenAI Codex gave substantial assistance with the
mathematics, the formalization, proof checking and the exposition, and that AI
is acknowledged as a tool and not listed as an author. The claim is recorded on
its claim page,
[[../wiki/problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]],
and the Lean file's kernel replay on
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0156_86a1df7c|its receipt]].
The public event records that date the claim are kept under
[evidence/](evidence/_index.md).

Source:
<https://conjectures.io/v1/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/pdfs/23c010b5-c7fe-4484-b3d3-4b4635fdd45b>.
No notice is printed on the file. It was supplied to Conjectures.io with the
record, whose terms of service (<https://conjectures.io/terms>, read 2026-10-14
for the
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io card]])
leave ownership with the submitter and license the material to Conjectures.io
alone; the term is reserved.

## Results

- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]] (p. 1): for every large $N$, a
  maximal Sidon set in $\{1,\ldots,N\}$ with at most $CN^{1/3}$ elements.
- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_1_2|Proposition 1.2]] (pp. 1–2): every
  maximal Sidon set in $\{1,\ldots,N\}$ has at least $(N/3)^{1/3}$ elements.
- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2|Proposition 4.2]] (p. 4), with Lemmas 2.1–2.3
  (pp. 2–3) and 3.1–3.2 (p. 3): covering alphabets of translates exist, with
  any prescribed separation of their pair sums.
- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|Proposition 5.1]] (p. 5): two covering
  alphabets and a modulus $K$ such that, for every $p$, one of them carries
  labels that are Sidon and sum-free modulo $K$.
- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_6_1|Lemma 6.1]] (p. 6): the seed with labeled anchors
  on a Sidon ruler is Sidon for every choice of labels.
- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|Proposition 7.1]] (pp. 6–8): one periodic
  word of labels covers every admissible local window.
- [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_8_2|Lemma 8.2]] (p. 9), with Lemma 8.1 (p. 9): some
  maximal Sidon subset of $[0,N)$ containing the seed and anchors has at most
  $14p$ elements.

**Read status.** Claims checked for the results above, read clause by clause on
the print; the proofs were read but not checked line by line. Theorem 1.1 is
also the content of the Lean file, whose kernel replay the receipt above
records.

**Bears on.** [[../wiki/problems/additive_bases/E0156/_index|#156]]: Theorem 1.1
answers the question yes, and with Proposition 1.2 gives the order of the least
maximal Sidon set in $\{1,\ldots,N\}$ up to constants.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
