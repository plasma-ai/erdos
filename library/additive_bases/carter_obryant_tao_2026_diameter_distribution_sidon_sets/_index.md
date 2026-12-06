---
name: additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets
desc: |
  An unrefereed preprint stating explicit lower bounds on the diameter of Sidon
  sets and gamma-Golomb rulers from window-and-table triples: a Sidon set A in
  [1,N] has |A| <= N^{1/2} + 0.945 N^{1/4} + 0.447, and |A| <= N^{1/2} +
  0.94304 N^{1/4} + 0.44466 when |A| >= 483; with bounds on the spread and the
  largest gap of dense Golomb rulers.
license: CC-BY-4.0
created: 2026-12-05T23:10:14Z
updated: 2026-12-05T23:10:14Z
---

# additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets

[[additive_bases/_index|..]]

[[additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/corollary_1_2|corollary_1_2]]: A Sidon set in [1,N] with k >= 483 elements has diameter at least
k^2 - 1.88607 k^{3/2} and k <= N^{1/2} + 0.94304 N^{1/4} + 0.44466, as the
paper states.

***

Daniel Carter, Kevin O'Bryant and Terence Tao, *On the diameter and
distribution of Sidon sets*, arXiv:2610.36207v1, submitted 26 October 2026, a
PDF of 34 pages with 9 figures, math.CO, MSC 05B10 (primary), 11B83 and 90C25.
The card was read against v1, the only version on the day of reading,
5 December 2026; its labels and page numbers are those of the PDF, the arXiv
HTML rendering numbering some statements differently. The arXiv record names
the Creative Commons Attribution 4.0 license
(<https://creativecommons.org/licenses/by/4.0/>; record
<https://arxiv.org/abs/2610.36207>, read 2026-12-05). No file of this source
is held here; the card cites the edition it names above.

**Digest.** A Sidon set is a set $A$ of integers in which $a+b=c+d$ with
$a,b,c,d\in A$ forces $\{a,b\}=\{c,d\}$; $\mathrm{diam}(A)$ is its largest
element minus its smallest, and $[1,N]$ is the set of integers from $1$ to
$N$. The paper's headline, Corollary 1.1 (p. 1), states for a Sidon set $A$
with $k\ge2$ elements

$$
\mathrm{diam}(A)\ \ge\ k^2\Bigl(\frac{1}{1+0.945/\sqrt k}-\frac{0.945}{\sqrt k}\Bigr)-1\ \ge\ k^2-1.89\,k^{3/2},
$$

and $|A|\le N^{1/2}+0.945\,N^{1/4}+0.447$ for every Sidon set
$A\subseteq[1,N]$.
[[additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/corollary_1_2|Corollary 1.2]]
(p. 1) improves the numbers for large $k$: a Sidon set $A\subseteq[1,N]$ with
$k\ge483$ elements has $\mathrm{diam}(A)\ge k^2-1.88607\,k^{3/2}$ and
$k\le N^{1/2}+0.94304\,N^{1/4}+0.44466$. The paper compares these (p. 2) with
the non-explicit $\mathrm{diam}(A)\ge k^2-1.98183\,k^{3/2}-O(k)$, the
previous asymptotic record, which it credits to
[[additive_bases/carter_2025_diameter_finite_sidon_sets/_index|Carter, Hunter and O'Bryant]],
whose card records the constant $1.96365$ there, and with the bound
$|A|\le N^{1/2}+0.9435\,N^{1/4}+O(1)$ that
[[additive_bases/hou_2026_improved_upper_bound_finite_sidon_sets/_index|Hou and Zhao]]
announced while it was in preparation; writing
$\mathrm{diam}(A)=k^2-b_kk^{3/2}$ for the densest $k$-element Sidon sets, it
states $\limsup_kb_k\le1.88607$.

A $\gamma$-Golomb ruler is a set of integers in which each nonzero integer is
a difference $a-b$ of at most $\gamma$ pairs of its elements (Definition 1.3,
p. 2), a Sidon set when $\gamma=1$. Corollary 1.4 (p. 3) states, for a
$\gamma$-Golomb ruler $A$ with $k\ge\max\{483,\gamma+1\}$ elements,

$$
\mathrm{diam}(A)\ \ge\ \frac{k^2}{\gamma}\Bigl(\frac{1}{1+0.94304\,(k-\gamma)k^{-3/2}}-\frac{0.94304}{\sqrt k}\Bigr)-1\ \ge\ \frac{1}{\gamma}\bigl(k^2-1.88607\,k^{3/2}\bigr),
$$

and $k\le\sqrt{\gamma N}+0.94304\sqrt[4]{\gamma N}+0.44466$ when
$A\subseteq[1,N]$. For a ruler with $\mathrm{diam}(A)\le(k^2-bk^{3/2})/\gamma$
and under the conditions stated there, Corollary 1.5 (p. 4) bounds
$|a_\ell-\frac{\ell}{k}a_k|$ by
$\sqrt{\delta(1-\delta)(2.668-b)}\,k^{7/4}/\gamma+O_{\gamma,b,\delta}(k^{3/2})$
and Corollary 1.6 (p. 4) the largest gap by $(4-b)k^{3/2}/\gamma+2$.

Every corollary comes from Theorem 2.3 (p. 6), stated through WT-triples
(Definition 2.1, p. 5): positive triples $(\upsilon,\alpha,\beta)$ for which
a random window $w$ on $[0,\upsilon]$ and a random table $t$ on
$[-\upsilon,\sigma]$ meet six conditions. For a $\gamma$-Golomb ruler $A$
with $k\ge\gamma+1$ elements and a WT-triple with
$k\ge4(1+\upsilon\sqrt{\beta/\alpha})^2$, the theorem's display (1) states

$$
\mathrm{diam}(A)\ \ge\ \frac{k^2}{\gamma}\Bigl(\frac{1}{1+(k-\gamma)k^{-3/2}\sqrt{\alpha\beta}}-\frac{\sqrt{\alpha\beta}}{k^{1/2}}\Bigr)-1,
$$

and its display (3) the asymptotic form
$k\le\sqrt{\gamma N}+\sqrt{\alpha\beta}\sqrt[4]{\gamma N}+\frac{\alpha\beta}{2}+O(N^{-1/4})$
for $A\subseteq[1,N]$. Lemma 2.2 (p. 6) lists the strong WT-triples
$(1,1,1)$, $(3,1.630563,0.547610)$ and $(10,0.944814,0.941259)$, proved by
exhibiting witnesses: step functions found by the computer optimization of
Section 6 (pp. 21--24) and described in Appendix A (Claims 4--6, pp. 29--34),
whose exact data and verification code the paper places in the authors'
repository <https://github.com/dcartermath/sidon-error>. The proofs on p. 7
insert the second triple for Corollary 1.1, using also the Distributed.net
computation of optimal Golomb rulers for $k\le28$, and the third for
Corollaries 1.2 and 1.4, and pass from (1) to the explicit bounds on $|A|$ by
an algebraic check that the paper describes and does not print. Section 3
(pp. 10--13) proves Theorem 2.3 by the Cauchy--Schwarz inequality, pairing a
scaled fattened indicator of $A$ with the window and the table; Section 4
(pp. 13--17) proves the distribution and gap theorems behind Corollaries 1.5
and 1.6; Section 5 (pp. 17--21) proves lower bounds on WT-triples, among them
$\alpha\beta>1/2$ for witnesses with $\mathbf E[t\ast w]$ continuous (Theorem
5.4, p. 18), and conjectures $2\sqrt{\alpha\beta}\gtrsim1.886$ for every
WT-triple (Conjecture 5.3, p. 18); Section 7 (pp. 24--26) poses open
questions. The disclosure (Section 1.5, p. 4) says that the work grew out of
efforts to use AlphaEvolve, that the final optimization and verification code
is in Python and written by hand, that an implementation in Julia written with
Claude Opus 4.8 from Section 6 and checked in Mathematica 15 gave results of
about the same quality, and that Claude Sonnet drew Figure 1.

**Formalization in the formal-papers collection.** The repository
`google-deepmind/formal-papers-2026` on GitHub, the 2026 part of a collection
of Lean 4 formalizations of research papers generated by AI systems, whose own
README says to expect mistakes, holds one of this paper in its folder
`arxiv/2610.36207`, read here at the repository's commit
`18792c65c1a00793f457747d168fb4eef3dd5513` of 5 December 2026
(<https://github.com/google-deepmind/formal-papers-2026/tree/18792c65c1a00793f457747d168fb4eef3dd5513/arxiv/2610.36207>),
licensed Apache-2.0. Its metadata (`formalization.yaml`) names Google DeepMind
as the author, the method as "autonomous" with the model "Gemini 4", the
paper's authors' endorsement as "not-contacted" and the review status as
"agent-reviewed"; its README calls it an AI-generated formalization adapted
from the preprint's source of 26 October 2026, and its toolchain file names
Lean 4 v4.36.0. The README
says that the paper's algebraic passage from (1) to the constant terms of its
size bounds does not establish them in every range, without saying that
either bound fails for a Sidon set: it gives integer pairs $(k,N)$ that meet
the inequalities used, among them $(30,617)$ for Corollary 1.1 and
$(483,213700)$ for Corollary 1.2, the latter satisfying (1) with the exact
triple of Claim 6 while $N^{1/2}+0.94304\,N^{1/4}+0.44466<483$, and it calls
$0.447$ unproved by Theorem 2.3 for $33\le k\le482$ and $0.44466$ for
$483\le k\le9349$. For a set `A : Finset ℤ` with `Set.IsAddSidon`, a
predicate defined outside the work's files, and `A ⊆ Finset.Icc 1 N`, its
theorems in `SidonCorollaries.lean` state: `card_le_sidon_repaired`,
$|A|\le\sqrt N+0.945\,N^{1/4}+0.472$ for every size;
`card_le_sidon_exact_of_le_32_or_large`, the paper's $+0.447$ for $|A|\le32$
or $|A|\ge483$, and `card_le_sidon_exact_of_large` the same for $|A|\ge920$;
`card_le_sidon_asymptotic_repaired`, $|A|\le\sqrt N+0.94304\,N^{1/4}+0.448$
for $|A|\ge483$; and `card_le_sidon_asymptotic_of_exact` and
`card_le_sidon_asymptotic_of_table`, the paper's $+0.44466$ for $|A|\ge9350$
and for $|A|\ge11050$. Its `addDiam_ge_sidon_asymptotic_of_isWTTriple`
states $\mathrm{diam}(A)\ge k^2-1.88607\,k^{3/2}$ for $k\ge483$, and its
`card_le_golomb_asymptotic_of_isWTTriple` the size bound of Corollary 1.4,
with $+0.44466$, for $\gamma\ge2$, where the README says it holds as printed.
The README lists six further points, in the proofs of Theorems 2.5 and 5.1,
in Section 6, in Appendix A and in the wording of Lemma 2.2, and says that
Theorems 2.5 and 5.1 hold as printed. The metadata's `axioms` field lists
`propext`, `Classical.choice` and `Quot.sound`, with a `sorry_count` of 0. In
the collection a megatheorem is a statement of its shared library `PaperLib`
(repository `google-deepmind/formal-papers`) backed by a private axiom. A
search made here on 2026-12-05, without a build, found that the work's imports
reach two modules of that library,
`PaperLib.Analysis.Fourier.BlockConvolution` and
`PaperLib.Combinatorics.Additive.Sidon`, and that neither declares a
megatheorem or an axiom, at the library revision the work's manifest pins
(`73c76b4ba5589d4214cc55baeacc7d3984d29c86`, 4 December 2026) and at its
revision of 5 December 2026 (`642cfe616ff9cac7357068d0bb3f4043ef4a7be6`); one
of the two files differs between the revisions, with the same imports.
Mathlib and the other libraries the work imports were not searched. Nothing of
the formalization was built or replayed here.

**Read status.** The introduction (Section 1, pp. 1--4), Section 2
(pp. 4--10), with the statements of the main theorems and the proofs of
Corollaries 1.1, 1.2 and 1.4 on p. 7, and Section 3 (pp. 10--13), which
proves Theorem 2.3, were read in full on the PDF's page images, with the arXiv
HTML text as a reading aid; Sections 4 to 7 and Appendix A (pp. 13--34) were
read by their headings and statements. Claims checked for Corollary 1.2,
Theorem 2.3 and Lemma 2.2; the proof of Theorem 2.3 was read through, not
step by step. The algebraic check from Theorem 2.3 to the constant terms of
Corollaries 1.1 and 1.2 was not redone, the witnesses of the WT-triples were
not checked, and nothing here is independently reviewed.

## Results

- [[additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/corollary_1_2|Corollary 1.2]]
  (p. 1): a Sidon set in $[1,N]$ with $k\ge483$ elements has
  $\mathrm{diam}(A)\ge k^2-1.88607\,k^{3/2}$ and
  $k\le N^{1/2}+0.94304\,N^{1/4}+0.44466$; proof p. 7, from Theorem 2.3
  (pp. 6 and 10--13) and Lemma 2.2 (p. 6).

## Bears on

- [[../wiki/problems/additive_bases/E0030/_index|Problem 30]]: Corollary 1.2
  states $h(N)\le\sqrt N+0.94304\,N^{1/4}+0.44466$ whenever $h(N)\ge483$, and
  Corollary 1.1 states $h(N)\le\sqrt N+0.945\,N^{1/4}+0.447$ for every $N$:
  explicit coefficients at the exponent $1/4$, which leave the problem's
  $O_\epsilon(N^\epsilon)$ question open. By Theorem 5.4 the paper's framework
  gives no coefficient below $1/\sqrt2$ for witnesses with $\mathbf E[t\ast w]$
  continuous, and Conjecture 5.3 expects none much below $0.943$.
