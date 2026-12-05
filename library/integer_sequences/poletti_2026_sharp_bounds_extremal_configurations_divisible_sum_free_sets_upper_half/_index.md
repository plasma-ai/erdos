---
name: integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half
desc: |
  States that, for r at least 3, a set in the upper half (M/2, M] of its
  maximum M in which no member divides a sum of exactly r larger members has
  at most the ceiling of M/(r+1) members once M is at least 128 r^2 (r+1),
  and names the sets that attain the bound.
license: CC-BY-4.0
created: 2026-12-05T00:03:29Z
updated: 2026-12-05T00:03:29Z
---

# integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half

[[integer_sequences/_index|..]]

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/evidence/_index|evidence/]]: Enumerates, for 3 and 4 summands, every upper-half set of small maximum
with property P_r and at least the stated largest size, and checks where
the bound and the extremal sets of Theorem 2 already hold.

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_1|theorem_1]]: States that a set in the upper half of its maximum M with property P_r and
at least (1/(r+1) - delta)M members has least member above (r-1)M/r, for M
at least 128 r^2 (r+1).

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2|theorem_2]]: States the exact largest size of a set in the upper half of its maximum M
with property P_r, for M at least 128 r^2 (r+1), the two families of sets
that attain it, and a bound on the gaps of a set close to it.

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_4|theorem_4]]: States that a set with property P_r and maximum M at least 128 r^2 (r+1)
whose part in (M/2, M] has at least (1/(r+1) - delta)M members has no
member at most M/2.

***

Pablo Poletti, *Sharp bounds and extremal configurations for divisible-sum-free
sets in the upper half*, preprint dated 2 December 2026 (7 pp.), Zenodo, version
1.0, DOI 10.5281/zenodo.24760882. The edition read is that PDF; labels and
pages below are its own. The same file is posted at alphaXiv.

**Standing.** An AI-assisted preprint that has not been peer reviewed. Its
closing section, "Use of AI tools", says that generative AI tools (ChatGPT,
Codex and Claude) were used in developing the mathematical arguments, checking
calculations, auditing proofs and drafting and revising the manuscript, and the
Zenodo record (read 2026-12-04) adds: "This work has not undergone human peer
review." The paper gives no Lean proof of its results. An arXiv search for its
title on 2026-12-05 found no record there. The results below are therefore what
the preprint states.

The paper concerns the version of
[[../wiki/problems/integer_sequences/E0013/_index|Problem 13]] with $r$
summands. A finite set $A$ of positive integers has property $\mathcal P_r$
when no member of $A$ divides a sum of exactly $r$ strictly larger members of
$A$, repetitions allowed (Section 2, p. 2). Throughout, $r\ge3$ is fixed, with
$\delta=1/(2r^2(r+1))$, $\alpha=1/(r+1)-\delta$ and the threshold
$T=128r^2(r+1)$. The results are about a set with maximum $M\ge T$ that lies in
the upper half $(M/2,M]$. Theorem 1 (p. 3) says that such a set with property
$\mathcal P_r$ and at least $\alpha M$ members has its least member above
$(r-1)M/r$. Theorem 2 (p. 5) gives the exact bound $|A|\le\lceil M/(r+1)\rceil$
for every such set, the two families of sets that attain it, and a bound on the
gaps of a set close to it; Corollary 3 (p. 5) restates the bound for subsets of
$(N/2,N]$ when $N\ge2T$. Theorem 4 (p. 6) says that a set with property
$\mathcal P_r$ and maximum $M\ge T$ whose part in $(M/2,M]$ has at least
$\alpha M$ members has no member in $[1,M/2]$. A remark (p. 6) gives
$\{5,7,8\}$, a set with property $\mathcal P_3$ and three members where
$\lceil8/4\rceil=2$, to show that some threshold is needed.

The proofs use Kneser's theorem in the cyclic groups $\mathbb Z/a\mathbb Z$ for
the first few members $a$ of the set, a common modulus that at least doubles
from one member to the next, and a reflection of the top of the set. The
introduction (p. 1) says the first two come from a Lean proof recorded at
Conjectures.io of the bound $|A|\le N/(r+1)+C_r$ for all subsets of
$\{1,\ldots,N\}$, whose statement `one_block` gives $N/(r+1)+6+r$ in the upper
half, and that the paper sharpens that estimate there.

The paper does not treat sets outside the upper half: "The unrestricted
eventual exact bound is outside the scope of this paper" (p. 1). Its closing
paragraph (p. 6) draws one consequence for them: for $M\ge T$, a set with
property $\mathcal P_r$ and more than $\lceil M/(r+1)\rceil$ members would have
more than $\delta M$ members in $[1,M/2]$; it adds that this does not rule such
a set out.

**License.** The Zenodo record, <https://doi.org/10.5281/zenodo.24760882>, read
2026-12-04, names the Creative Commons Attribution 4.0 International license.
The file prints no notice. The alphaXiv page of the same file, read the same
day, shows that site's non-exclusive distribution license; the Zenodo record
is the author's deposit of the edition held here and names the open license,
so the term is CC-BY-4.0. The library holds the PDF and its transcription.

**Read status.** Claims checked for Theorems 1, 2 and 4, Corollary 3 and the two
examples ($\{5,6,9\}$, p. 2, and $\{5,7,8\}$, p. 6), read clause by clause on
the print on 2026-12-04. The proofs of the three theorems (pp. 3--6) were also
read that day step by step, each inequality recomputed, and no error was found.
That reading is not a filed check, so the results are recorded as stated, not
as verified here. [evidence/](evidence/_index.md) keeps a search of small
maxima, far below $T$, where the theorems claim nothing: for $r=3$ and $M\le72$
and for $r=4$ and $M\le80$ a set in $(M/2,M]$ with more than
$\lceil M/(r+1)\rceil$ members exists only at $M=3,7,8,11$ ($r=3$) and
$M=4,5,10$ ($r=4$), and the largest sets are exactly the two families of
Theorem 2 for every $M\ge32$ ($r=3$) and $M\ge41$ ($r=4$) in those ranges.

Source: <https://doi.org/10.5281/zenodo.24760882>.

**Bears on.** [[../wiki/problems/integer_sequences/E0013/_index|#13]]

**Results.**

- Theorem 1 (p. 3): a set in $(M/2,M]$ with property $\mathcal P_r$, maximum
  $M\ge T$ and at least $\alpha M$ members has least member above $(r-1)M/r$
  (result page
  [[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_1|theorem_1]]).
- Theorem 2 (p. 5), with Corollary 3: such a set has at most
  $\lceil M/(r+1)\rceil$ members, with the sets that attain the bound and a
  bound on the gaps of a nearly largest set (result page
  [[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2|theorem_2]]).
- Theorem 4 (p. 6): a set with property $\mathcal P_r$ and maximum $M\ge T$
  whose upper half has at least $\alpha M$ members lies in its upper half
  (result page
  [[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_4|theorem_4]]).
