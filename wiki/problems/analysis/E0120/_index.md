---
name: problems/analysis/E0120
title: Problem 120
desc: |
  Asks whether, for every infinite set $A$ of reals, some set of positive
  measure contains no affine copy $aA+b$ with $a\neq0$.
tags:
- Combinatorics
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T02:20:28Z
---

# Problem 120

[[problems/analysis/_index|..]]

[[problems/analysis/E0120/claims/_index|claims/]]: The 6 claim pages of Problem 120, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subseteq\mathbb{R}$ be an infinite set. Must there be a
set $E\subset \mathbb{R}$ of positive measure which does not contain any set of
the shape $aA+b$ for some $a,b\in\mathbb{R}$ and $a\neq 0$?

**Status.** Open. Bloom's catalog labeled the problem OPEN (page last edited 23
January 2026). The derived standing is open. None of the claims below touches
the general question, and the one claim of the full conjecture, by
[[problems/analysis/E0120/claims/2020_01_08_cruz_lai_pramanik|Cruz, Lai and Pramanik in 2020]],
was withdrawn by its authors.

The erdosproblems.com commentary names the dyadic sequence
$\{1,1/2,1/4,\ldots\}$ as an open special case. That case is settled by an
accepted partial claim of the OpenAI mathematics release,
[[problems/analysis/E0120/claims/2026_10_06_openai_i|the dyadic case]]. This
corpus's verification built and audited its Lean declaration. Four pending
partial claims assert further special cases. One is the release's
[[problems/analysis/E0120/claims/2026_10_06_openai_ii|geometric-progression case for each fixed ratio]],
of which only the ratio $1/2$ is formally verified. The curator's blog post
[[../library/number_theory/bloom_2026_erdos_problems_openai_proofs/_index|Erdős problems in the OpenAI proofs]]
(8 October 2026) lists that claim, as a claim and not an endorsement, and says
that it is formalized only for the ratio $1/2$. An arXiv preprint of Jiang and
Xi adapts the release's construction to
[[problems/analysis/E0120/claims/2026_10_08_jiang_xi|every positive null sequence whose adjacent ratios stay bounded away from $0$]],
which contains both geometric cases. The other two are arXiv preprints of 2026
by Iosevich and coauthors, on
[[problems/analysis/E0120/claims/2026_07_03_mora_cuellar_iosevich_kulkarni_rojas_aravena_yavicoli|sums and differences of a geometric sequence and an infinite set]]
and on
[[problems/analysis/E0120/claims/2026_09_03_iosevich_kulkarni_mora_cuellar_rojas_aravena_yavicoli|sets supporting a Rajchman measure]].

**Source.** [erdosproblems.com/120](https://www.erdosproblems.com/120), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #120,
https://www.erdosproblems.com/120.

**References.**

- [JLM24] Y. Jung and C.-K. Lai and Y. Mooroogen, Fifty years of the Erdős
  similarity conjecture. arXiv:2412.11062 (2024). Library home:
  [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/_index|jung_2024_fifty_years_erdos_similarity_conjecture]].
- [OAI26a] OpenAI, The dyadic case of the Erdős similarity conjecture. OpenAI
  Math Release preprint, 25 September 2026; a release manuscript with no journal
  or arXiv record. Theorem 1.1, p. 2. Library home:
  [[../library/analysis/openai_2026_dyadic_case_erdos_similarity_conjecture/_index|openai_2026_dyadic_case_erdos_similarity_conjecture]].
- [OAI26b] OpenAI, The geometric case of the Erdős similarity conjecture. OpenAI
  Math Release preprint, 5 October 2026; a release manuscript with no journal or
  arXiv record. Theorem 1.1, p. 1. Library home:
  [[../library/analysis/openai_2026_geometric_case_erdos_similarity_conjecture/_index|openai_2026_geometric_case_erdos_similarity_conjecture]].
- [St20] Steinhaus, Hugo, Sur les distances des points dans les ensembles de
  mesure positive. Fund. Math. 1 (1920), 93-104. DOI: 10.4064/fm-1-1-93-104.
  Library home:
  [[../library/analysis/steinhaus_1920_sur_les_distances_des_points_dans/_index|steinhaus_1920_sur_les_distances_des_points_dans]].
- [Er78] Erdős, P., Set-theoretic, measure-theoretic, combinatorial, and
  number-theoretic problems concerning point sets in Euclidean space. Real Anal.
  Exchange 4 (1978/79), no. 2, 113--138. Library home:
  [[../library/discrete_geometry/erdos_1978_set_theoretic/_index|erdos_1978_set_theoretic]].
- [Sv00] Svetic, R. E., The Erdős similarity problem: a survey. Real Anal.
  Exchange (2000/01), 525-539.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/120.lean).
The OpenAI release's Lean declaration for the dyadic case, built and audited by
the corpus's verification, is recorded on
[[problems/analysis/E0120/claims/2026_10_06_openai_i|its claim page]]; it fixes
the set $\{2^{-n}:n\ge1\}$ and certifies no other infinite set, in particular no
geometric progression of another ratio.

## Current assessment

**The question (erdosproblems.com formulation accessed 2026-09-04; page last
edited 23 January 2026).** The statement above, the Erdős similarity conjecture:
for every infinite $A\subseteq\mathbb{R}$ a set of positive measure containing
no nontrivial affine copy $aA+b$, $a\ne0$. The erdosproblems.com commentary
reduces the question: a set that is unbounded or dense in some interval is
avoided, so it is enough to treat a strictly decreasing sequence tending to $0$;
no finite set is avoided (erdosproblems.com credits Steinhaus [St20], whose 1920
paper proves the distance-set theorem, Theoreme VIII, p. 99, covering two-point
sets), so the hypothesis that $A$ is infinite is needed; the conjecture holds in
many special cases, and the commentary names the dyadic sequence
$\{1,1/2,1/4,\ldots\}$ as an open one, Problem 94 on Green's list, pointing
to the surveys of Svetic [Sv00] and of Jung, Lai and Mooroogen [JLM24] for
the known cases. The label was OPEN, the tab of proof claims is empty, and the
discussion thread carries three comments.

**Known results.** The survey [JLM24], whose card this corpus holds, records the
theorem of Eigen and of Falconer that a decreasing sequence $a_n\to0$ with
$a_{n+1}/a_n\to1$ is not measure universal (Theorem 1.3), Bourgain's theorem
that a sum $A_1+A_2+A_3$ of three infinite sets is avoided (its Theorem 1.4),
results of Kolountzakis, and variants of the conjecture (bi-Lipschitz,
topological, and "in the large"). Its Section 3 treats the original question for
uncountable sets: a Cantor set of positive Newhouse thickness is not measure
universal (Theorem 3.6, Gallagher, Lai and Weber), and by its Section 3.3
neither is a Cantor set of positive Hausdorff dimension (Corollary 3.8). Its
status line, a 2024 record, says the conjecture is open for exponentially
decaying sequences such as $2^{-n}$ and for Cantor sets of zero Newhouse
thickness and zero Hausdorff dimension. The 1978 survey of Erdős [Er78] states
the conjecture for every infinite set on the line (its card is
[[../library/discrete_geometry/erdos_1978_set_theoretic/_index|erdos_1978_set_theoretic]]);
the manuscripts below cite his 1974 problem list instead. A 2020 preprint of
Cruz, Lai and Pramanik claimed the full conjecture and was withdrawn three days
later over a gap in its Proposition 3.3; its
[[problems/analysis/E0120/claims/2020_01_08_cruz_lai_pramanik|claim page]]
records the claim and the withdrawal. Two arXiv preprints of 2026 that
predate the release, both cited in its geometric manuscript, give further
special cases. Mora Cuellar, Iosevich, Kulkarni, Rojas Aravena and Yavicoli
([arXiv:2607.03584](https://arxiv.org/abs/2607.03584), 3 July 2026) state that
for every infinite $A\subseteq\mathbb{R}$, every $a\ne0$ and every $0<|r|<1$
neither $\{ar^n:n\ge1\}+A$ nor $\{ar^n:n\ge1\}-A$ is measure universal, and the
same for any set containing a lacunary sequence $(b_n)$ with $-\log b_n=O(n)$ in
place of the geometric sequence; this is a two-summand analogue of Bourgain's
three-set theorem, in the two-set regime that theorem leaves open, and it does
not cover a single geometric progression, the case the release claims
([[problems/analysis/E0120/claims/2026_07_03_mora_cuellar_iosevich_kulkarni_rojas_aravena_yavicoli|claim page]]).
Iosevich, Kulkarni, Mora Cuéllar, Rojas Aravena and Yavicoli
([arXiv:2609.04456](https://arxiv.org/abs/2609.04456), 3 September 2026) state
that every set supporting a probability measure whose Fourier–Stieltjes
transform tends to zero at infinity, a Rajchman measure, is avoided by a closed
$1$-periodic set of relative measure at least $1-\varepsilon$ in every unit
interval
([[problems/analysis/E0120/claims/2026_09_03_iosevich_kulkarni_mora_cuellar_rojas_aravena_yavicoli|claim page]]).
Both claim pages rest on the arXiv record and abstract, and both stay claimed.

**The release's claims.** Two manuscripts of the OpenAI mathematics release
claim the geometric cases. [OAI26a] proves, for every $\eta\in(0,1)$, a compact
$E\subseteq[0,1]$ of measure above $1-\eta$ containing no $x+s\{2^{-n}\}$ with
$s\ne0$ of either sign, the dyadic case erdosproblems.com names as open;
[[problems/analysis/E0120/claims/2026_10_06_openai_i|its claim page]] is accepted
as partial on the comparator theorem `OAI.Problem310.dyadic_affine_avoidance`,
which this corpus's verification built at the pinned revision, checked for its
axioms, matched to its comparator challenge and audited clause by clause against
the claim. [OAI26b] claims the same conclusion for $\{q^n:n\ge1\}$ with every
fixed ratio $q\in(0,1)$, the avoiding set depending on $q$, on
[[problems/analysis/E0120/claims/2026_10_06_openai_ii|its claim page]]; it has no
formalization of its own, and the dyadic declaration certifies only its instance
$q=1/2$. Both manuscripts say that the conjecture for arbitrary infinite sets is
not addressed. Both are partial claims: they claim the question for geometric
progressions and for sets containing an affine copy of one, and leave every
other infinite set, in particular the lacunary sequences that are not geometric
progressions and the Cantor sets named above, where the surveys left them.
Neither manuscript is refereed, posted to arXiv or reviewed by anyone
independent of the claimant. The dyadic claim is accepted on its formalization
alone and the geometric claim stays claimed; both being partial, the problem's
derived standing is open. Their claim pages rest on the theorem statements, read
clause by clause on the result pages of the cards; no proof step was checked.

**Null sequences with ratios bounded below.** Kan Jiang and Lifeng Xi
([arXiv:2610.11449v1](https://arxiv.org/abs/2610.11449v1), 8 October 2026)
claim the release's conclusion for every sequence of positive reals $a_n\to0$
with $\liminf a_{n+1}/a_n>0$, monotone or not: for every $\eta\in(0,1)$ a
compact $E\subseteq[0,1]$ of measure above $1-\eta$ such that every copy
$x+s\{a_n\}$ with $s\ne0$ has a point outside $E$ (Theorem 1.1;
[[problems/analysis/E0120/claims/2026_10_08_jiang_xi|claim page]]). The case
$a_n=q^n$ is the release's geometric theorem [OAI26b] for each ratio, in the
same form, and $q=1/2$ is the dyadic theorem [OAI26a]; ratios tending to $1$
give the theorem of Eigen and Falconer. The paper credits the finite-tree
construction and the geometric case to the release manuscripts and writes the
adapted proof out in full, so it is a second written proof of the geometric
claim, not a review of it. Its Corollary 6.1 also gives one avoiding set for
any countable family of such sequences, so for countably many ratios at once,
which [OAI26b] does not assert. The preprint is unrefereed and unreviewed, so
its claim stays claimed, and the geometric claim keeps its own standing.

**What remains open.** A set that contains no copy of a subset of $A$
contains no copy of $A$; an unbounded set is avoided by any bounded set of
positive measure; and a bounded infinite set contains a positive null sequence
after a translation and possibly a reflection. So if Jiang and Xi's theorem
holds, the question is settled for every infinite set with an accumulation
point $p$ approached from one side by points of the set whose distances to $p$
shrink by at most a fixed factor at each step. It stays open for the bounded
infinite sets with no accumulation point of that kind: at each accumulation
point $p$ and on each side of it, for every $\alpha\in(0,1)$ there are
arbitrarily small $t>0$ such that no point of the set on that side lies at
distance between $\alpha t$ and $t$ from $p$. Among positive null sequences
these are exactly the sequences whose terms, listed in decreasing order, have
$\liminf a_{n+1}/a_n=0$, such as $2^{-2^n}$, the paper's example of where its
estimate fails, or $1/n!$. None of the claims recorded here reaches them, and
the whole conjecture reduces to them, as the paper's closing remark notes:
every positive null sequence has a subsequence $(c_j)$ with
$c_{j+1}\le2^{-j}c_j$. Among uncountable sets they include the Cantor sets
whose dissection ratios tend to $0$, which have Hausdorff dimension zero; the
Rajchman-measure claim above reaches those of them that support such a
measure.

**Search scope.** The erdosproblems.com problem page and proof-claims tab, the
release's two manuscripts, family Lean page and comparator file (linked at the
pinned revision from the claim pages), the library cards named above, and the
bibliographies of the two release manuscripts, from which the 2026 preprints in
Known results come. A later search of arXiv's new mathematics listings found
Jiang and Xi's preprint. No other literature search was made; the refereed
theorems Known results cites through [JLM24] are not separately listed in
References.

**A deduction and its scope.**
[[research/erdos_120/superlacunary_route_obstructions|A superlacunary test for similarity criteria]] gives the author-recorded
argument and source boundaries: the sequence 2 to the minus 2 to the j escapes ratio, sumset, and Fourier-decaying-measure hypotheses; these are method obstructions, not a similarity counterexample.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/_index|jung_2024_fifty_years_erdos_similarity_conjecture]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/corollary_3_8|jung_2024_fifty_years_erdos_similarity_conjecture / corollary_3_8]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_3|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_1_3]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_4|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_1_4]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_5|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_1_5]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_1_6|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_1_6]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_2_1|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_2_1]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_3_6|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_3_6]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_4_2|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_4_2]]
- [[../library/analysis/jung_2024_fifty_years_erdos_similarity_conjecture/theorem_7_1|jung_2024_fifty_years_erdos_similarity_conjecture / theorem_7_1]]
- [[../library/analysis/openai_2026_dyadic_case_erdos_similarity_conjecture/_index|openai_2026_dyadic_case_erdos_similarity_conjecture]]
- [[../library/analysis/openai_2026_dyadic_case_erdos_similarity_conjecture/lemma_2_1|openai_2026_dyadic_case_erdos_similarity_conjecture / lemma_2_1]]
- [[../library/analysis/openai_2026_dyadic_case_erdos_similarity_conjecture/theorem_1_1|openai_2026_dyadic_case_erdos_similarity_conjecture / theorem_1_1]]
- [[../library/analysis/openai_2026_geometric_case_erdos_similarity_conjecture/_index|openai_2026_geometric_case_erdos_similarity_conjecture]]
- [[../library/analysis/openai_2026_geometric_case_erdos_similarity_conjecture/proposition_2_1|openai_2026_geometric_case_erdos_similarity_conjecture / proposition_2_1]]
- [[../library/analysis/openai_2026_geometric_case_erdos_similarity_conjecture/theorem_1_1|openai_2026_geometric_case_erdos_similarity_conjecture / theorem_1_1]]
- [[../library/analysis/steinhaus_1920_sur_les_distances_des_points_dans/_index|steinhaus_1920_sur_les_distances_des_points_dans]]
- [[../library/discrete_geometry/erdos_1978_set_theoretic/_index|erdos_1978_set_theoretic]]
- [[../library/discrete_geometry/erdos_1978_set_theoretic/conjecture_p123|erdos_1978_set_theoretic / conjecture_p123]]
- [[../library/number_theory/bloom_2026_erdos_problems_openai_proofs/_index|bloom_2026_erdos_problems_openai_proofs]]

<!-- END problem library links -->
