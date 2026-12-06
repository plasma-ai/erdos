---
name: analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets
title: "Kolountzakis: Sets of full measure avoiding Cantor sets"
desc: |
  Shows that a symmetric Cantor set whose n-th stage intervals have length l_n
  with -log l_n = o(2^{n^{1-epsilon}}) for some epsilon > 0 is avoided by a
  set of full measure in [0,1] (Theorem 1.3), and records that Bourgain's
  three-sum theorem makes every symmetric Cantor set not universal in measure.
license: CC-BY-4.0
created: 2026-12-05T23:48:24Z
updated: 2026-12-05T23:48:24Z
---

# Kolountzakis: Sets of full measure avoiding Cantor sets

[[analysis/_index|..]]

[[analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/section_1_2|section_1_2]]: An unlabeled observation in Section 1.2 of Kolountzakis's paper, credited
there to its referee: the left endpoints of a symmetric Cantor set form a
sum of three infinite sets, so by Bourgain's theorem every symmetric Cantor
set is not universal in measure.

***

Mihail N. Kolountzakis, *Sets of full measure avoiding Cantor sets*,
arXiv:2209.10823v2, v1 submitted 22 September 2022, v2 of 8 January 2023 with
the comment "Minor changes done after the referee's report", 11 pages,
math.CA, MSC 28A80 and 05D40; the PDF prints the date September 13, 2022. The
survey of Jung, Lai and Mooroogen
([[analysis/jung_2024_fifty_years_erdos_similarity_conjecture/_index|card]])
gives its journal version as Bull. Hellenic Math. Soc. **67** (2023), 1--11,
MR 4541680; that print was not read. The card was read against v2, whose
labels and pages it cites. The arXiv record names the Creative Commons
Attribution 4.0 license (<https://creativecommons.org/licenses/by/4.0/>;
record <https://arxiv.org/abs/2209.10823>, read 2026-12-05). No file of this
source is held here; the card cites the edition it names above.

**Digest.** Section 1.1 (pp. 1--2) defines a set $A$ as universal in measure
when every measurable set of positive measure contains an affine copy
$x+tA$, $t\ne0$ (Definition 1.1), and restates the criterion of the author's
paper of 1997
([[analysis/kolountzakis_1997_infinite_patterns_that_can_be_avoided_by_measure/theorem_3|Theorem 3 there]])
as Theorem 1.1, for arbitrarily large $n$, with the denominator $a_1-a_n$ in
place of $a_1$; its footnote 2 calls the two "equivalent formulations", since
$A$ may be translated. From it the paper deduces that no set of positive
measure is universal. Section 1.2 (pp. 3--4) defines symmetric Cantor sets
and observes, crediting the remark to its referee, that Bourgain's theorem on
sums of three infinite sets makes every one of them not universal
([[analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/section_1_2|Section 1.2]]).
Its Theorem 1.2 (p. 4) obtains the same conclusion from Theorem 1.1 for those
with $\ell_n<d_n$ and $-\log\ell_{n_k}=o(2^{n_k})$ along a subsequence, and
Remark 1.1 calls that result suboptimal against the corollary of Bourgain's
theorem but the corollary fragile: moving the removed intervals a little,
differently in each interval, destroys the additive structure, while, the
remark says, the proof of Theorem 1.2 still goes through. Section 1.3
(pp. 4--6) turns to avoiding sets of full measure, which no countable set
admits, recalls that Gallagher, Lai and Weber avoid every Cantor set of
positive Newhouse thickness by one set of full measure, gives the thickness
of a symmetric Cantor set as $\inf_n\ell_n/d_n$ (display (1.5), p. 5), and
states Theorem 1.3 (p. 5): a
symmetric Cantor set $C$ with $-\log\ell_n=o(2^{n^{1-\epsilon}})$ for some
$\epsilon>0$ is avoided by some $E\subseteq[0,1]$ of measure $1$, that is,
$x+tC\not\subseteq E$ for all real $x$ and $t\ne0$. Section 2 (pp. 6--10)
proves Theorem 1.3 by a random construction, a modification of the proof of
Theorem 3 of the 1997 paper.

**Read status.** The whole of v2 was read: pp. 1--5 on the page images and in
the text layer, Section 2 and the references (pp. 6--11) in the text layer.
Claims checked, clause by clause: Definition 1.1, the definition of symmetric
Cantor sets and the observation of Section 1.2 with its footnotes 3 and 4
(p. 3), and Theorem 1.1 with footnote 2 (p. 2), compared with Theorem 3 of
the 1997 paper in the author's copy. Theorems 1.2 and 1.3 were read as
statements, and the proofs were read through, not checked step by step.
Nothing here is independently reviewed.

## Results

- [[analysis/kolountzakis_2023_sets_full_measure_avoiding_cantor_sets/section_1_2|Section 1.2]]
  (p. 3; no label): the left endpoints of a symmetric Cantor set form a sum
  of three infinite sets, so by Bourgain's theorem the set is not universal.

## Bears on

- [[../wiki/problems/analysis/E0120/_index|Problem 120]]: the observation of
  Section 1.2 answers the question yes for every symmetric Cantor set in the
  paper's sense, whatever its thickness or dimension, among them those whose
  dissection ratios stay below $1/3$ and tend to $0$, which have zero
  Newhouse thickness by display (1.5) and zero Hausdorff dimension. Theorem
  1.3 gives the stronger avoidance by a set of full measure for the symmetric
  Cantor sets that thin out slowly enough.
