---
name: set_theory/larson_2000_ordinal_partition_avoiding_pentagrams
desc: |
  Larson's 2000 graph on Darby's good sets of finite sequences with no
  independent set of full order type and no five pairwise joined vertices:
  ω^α ↛ (ω^α, 5)^2 for every countable α additively but not multiplicatively
  indecomposable (Theorem 4.1), so ω^{ω^2} ↛ (ω^{ω^2}, 5)^2, sharpening
  Darby's 6 to a 5.
license: reserved
created: 2026-12-05T02:32:30Z
updated: 2026-12-05T02:32:30Z
---

# set_theory/larson_2000_ordinal_partition_avoiding_pentagrams

[[set_theory/_index|..]]

[[set_theory/larson_2000_ordinal_partition_avoiding_pentagrams/theorem_4_1|theorem_4_1]]: Larson's main theorem: for every countable α that is additively but not
multiplicatively indecomposable there is a graph on ω^α with no independent
set of order type ω^α and no five pairwise joined vertices; at α = ω^2 it
is ω^{ω^2} ↛ (ω^{ω^2}, 5)^2, the sharpened counterexample of Problem 118.

***

Jean A. Larson, *An Ordinal Partition Avoiding Pentagrams*, The Journal of
Symbolic Logic **65** (2000), no. 3, 969--978, DOI 10.2307/2586684 (the
first page prints "Volume 65. Number 3, Sept. 2000"; the DOI is not printed
on the pages, and JSTOR's cover page gives the stable URL
<https://www.jstor.org/stable/2586684>); received February 18, 1997; the
author at the Department of Mathematics, University of Florida, Gainesville;
a footnote on p. 969 records partial support from a National Science
Foundation grant. Cited as [La00] on the problem page. The edition cited is
the published article; no preprint or repository version is known here. Of
its sixteen references (pp. 977--978), the library files [1] Baumgartner
1989 as
[[set_theory/baumgartner_1989_remarks_partition_ordinals/_index|baumgartner_1989_remarks_partition_ordinals]]
(the printed entry titles it "Remarks on partition relations for
$\omega_1$"; the card's title is "Remarks on partition ordinals", in the same
volume and pages), [2] Chang 1972 as
[[set_theory/chang_1972_partition_theorem_complete_graph_omega_omega/_index|chang_1972_partition_theorem_complete_graph_omega_omega]],
[4] Darby 1999 as
[[set_theory/darby_1999_negative_partition_relations_ordinals/_index|darby_1999_negative_partition_relations_ordinals]],
[6] Erdős 1987 as
[[set_theory/erdos_1987_problems_finite_infinite_graphs/_index|erdos_1987_problems_finite_infinite_graphs]],
[10] Galvin and Larson 1975 as
[[set_theory/galvin_nd_pinning_countable_ordinals/_index|galvin_nd_pinning_countable_ordinals]]
and [13] Ramsey 1930 as
[[ramsey_theory/ramsey_1930_problem_formal_logic/_index|ramsey_1930_problem_formal_logic]];
[14] is Schipperus's 1999 thesis, whose journal version is filed as
[[set_theory/schipperus_2010_countable_partition_ordinals/_index|schipperus_2010_countable_partition_ordinals]];
[3] (Darby, private communication), [5] (Darby and Larson, "in
preparation"), [7] Erdős and Hajnal 1971, [8] Erdős and Milner 1972, [9]
Galvin's 1971 lecture notes, [11] Larson 1973, [12] Milner's 1962 thesis,
[15] Specker 1957 and [16] Williams 1977 have no card here.

The copy read for this card is JSTOR's PDF of the printed article: 11 pages,
PDF p. 1 being JSTOR's cover page and printed pp. 969--978 PDF pp. 2--11
(printed p. $n$ is PDF p. $n-967$), page images scanned at 600 dpi under an
OCR text layer that reads the prose and garbles the mathematics. Provenance:
the copy came from JSTOR, stable URL <https://www.jstor.org/stable/2586684>;
423,296 bytes. Terms: p. 969 prints "© 2000. Association for Symbolic Logic"
above "0022-4812/00/6503-0001/\$2.00"; JSTOR's cover page prints "Your use of
the JSTOR archive indicates your acceptance of the Terms & Conditions of Use,
available at https://about.jstor.org/terms", and every page "All use subject
to https://about.jstor.org/terms". The publisher's page for the article,
reached from the DOI at
<https://www.cambridge.org/core/product/identifier/S0022481200011750/type/journal_article>
and read on 2026-12-05, gives "Copyright © Association for Symbolic Logic
2000" and names no open license; every other right reserved.

Read status: all eleven pages were read on the page images, every printed
page at 300 dpi, with 600 dpi crops where a mark was in doubt. Claims
checked, clause by clause: the abstract, the introduction's relations
(1)--(5) and the sharpness remark (pp. 969--970); the indecomposability
definitions, Definition 1.1, Lemma 1.2, Definitions 1.3--1.5 and Lemma 1.6
(pp. 970--972); Definitions 2.1--2.4, Lemmas 2.5--2.7, Corollary 2.8 and
Lemmas 2.9--2.10 (pp. 972--974); Definition 3.1 and Lemmas 3.2--3.10
(pp. 974--977); Theorem 4.1, Theorem 4.2, Corollary 4.3 and the closing
questions (p. 977); the references (pp. 977--978). Proofs: the proofs of
Lemma 1.2, Lemma 2.10 and Theorem 4.1 were followed given the lemmas they
cite, the placement of box coordinates in Lemma 2.10 recomputed here; the
proofs of Lemmas 3.2--3.10 were read in full and not checked step by step.
Lemmas 1.6, 2.5, 2.7 and 2.9 and Corollary 2.8 are quoted from Darby and
Galvin without proof. Nothing here is independently reviewed.

## Contents

- Abstract and introduction (pp. 969--970, page images). The abstract states
  the main result in the exponent form: for $\alpha=\gamma+\delta$ with
  $\gamma\ge\delta>0$ there is a graph on $\omega^{\omega^\alpha}$ with no
  independent set of order type $\omega^{\omega^\alpha}$ and no pentagram,
  "a set of five points with all pairs joined by edges", that is
  $\omega^{\omega^\alpha}\not\to(\omega^{\omega^\alpha},5)^2$; it does not
  say that $\alpha$ is countable, which Theorem 4.1 assumes. The
  introduction defines $\alpha\to(\beta,\gamma)^2$, recalls Specker's
  $\omega^2\to(\omega^2,m)^2$ and $\omega^n\not\to(\omega^n,3)^2$ for
  $2<n<\omega$, the results of Chang and Milner for $\omega^\omega$ and
  Galvin's theorem that $\alpha\to(\alpha,3)^2$ forces
  $\alpha=\omega^{\omega^\beta}$, and lists five relations: Darby's [4]
  (1) $\omega^{\omega^2}\to(\omega^{\omega^2},3)^2$, (2) the 6-relation for
  $\beta$ a sum of two terms and (3) the 4-relation for three, which
  Schipperus [14] also proved "unaware of Darby's work", and Schipperus's (4)
  3-relation for $\beta$ AI or a sum of two AI ordinals and (5) its failure
  for four terms. Hence $\omega^{\omega^2}$ is "the first ordinal with the
  property that $\alpha\to(\alpha,3)^2$ but $\alpha\not\to(\alpha,m)^2$ for
  some $m<\omega$", and Darby and Schipperus "independently solved the
  question of Erdős on the existence of such an ordinal posed in 1985 in
  [6]" (p. 970). The paper's result is called sharp because "Darby and
  Larson [5] have shown that $\omega^{\omega^2}\to(\omega^{\omega^2},4)^2$"
  (p. 970), where [5] is listed as "in preparation" (p. 978). Filing
  observations: Darby's 1999 paper, as its card records, lists the same
  positive relation as its Theorem 6.6, credited to Larson alone and without
  proof, and Schipperus (p. 1197) reports it as Larson's; neither this paper
  nor those two prove it.
- § 1, Representing ordinals (pp. 970--972, page images). Additive,
  multiplicative and exponential indecomposability (AI, MI, EI) and the
  normal forms; the ordinals that are AI but not MI are exactly the powers of
  $\omega$ with exponent not AI (p. 970). Galvin's good subsets of the
  finite increasing sequences $[\omega]^{<\omega}$ (Definition 1.1), which are
  well ordered lexicographically (Lemma 1.2, with proof), Darby's cofinal
  sequences $S(\alpha)$ (Definition 1.3), concatenation of sets of sequences
  (Definition 1.4) and Darby's sets $G_\alpha$ (Definition 1.5), good and of
  order type $\omega^\alpha$ for $\alpha<\omega_1$ (Lemma 1.6, Darby, stated
  without proof).
- § 2, The graphs (pp. 972--974, page images). Galvin's prefixes and Darby's
  level prefixes and box coordinates (Definitions 2.1--2.2); the graph
  $\mathscr{G}_\alpha=(G_\alpha,E_\alpha)$ for $\alpha$ AI but not MI
  (Definition 2.3), joining $\boldsymbol{u}$ and $\boldsymbol{v}$ when they
  split into six and five interleaved pieces with box coordinates in
  prescribed pieces; Galvin's maximal prefixes (Definition 2.4,
  Lemmas 2.5--2.6); two properties of Darby's $(k,n)$ sets (Lemma 2.7), the
  existence of $(k,n)$ sets in large sets (Corollary 2.8) and Darby's
  criterion for box coordinates in a segment between maximal prefixes
  (Lemma 2.9, which the paper says it derived from two lemmas of Darby's).
  Lemma 2.10, proved: every subset of $G_\alpha$ of order type
  $\omega^\alpha$ contains an edge. Filing observation: Corollary 2.8 prints
  its hypothesis as "$\operatorname{otp}(W)=\omega^{\overline{\alpha}}$"
  [sic] where the text before it and Lemma 2.10 use order type
  $\omega^\alpha$; it reads as a misprint.
- § 3, Pentagrams (pp. 974--977, page images). A diagram names the pieces of
  an edge (Open, left, Core, right, Close on one side; Low, twixt, mid,
  tween, High on the other); Lemmas 3.2--3.9 relate the box coordinates of
  the pieces of the three edges of a triangle, and Lemma 3.10 shows, by
  contradiction, that $\mathscr{G}_\alpha$ has no pentagram.
- § 4, Theorem proved and directions for further research (p. 977, page
  image). Theorem 4.1, quoted: "If $\alpha<\omega_1$ is AI but not MI, then
  $\omega^\alpha\not\to(\omega^\alpha,5)^2$", from Lemmas 2.10 and 3.10. The
  section then recalls that the 3-relation holds for
  $\omega^{\omega^\beta}$ with $\beta$ AI or a sum of exactly two AI
  ordinals ("see Darby [3] (for $\beta=2$) and Schipperus [14]", [3] being a
  private communication) and fails for four terms, and asks whether
  $\omega^{\omega^3}\to(\omega^{\omega^3},3)^2$, the first case of Problem
  592's question that those results leave open; a yes would answer Erdős
  and Hajnal's question [7] for an order type $\Phi$ with
  $\Phi\to(\Phi,3)^2$ but $\Phi\not\to(\Phi,4)^2$. It states Erdős and
  Milner's Theorem 4.2 and Corollary 4.3 without proof (Theorem 4.2's
  hypothesis names $m<\omega$ while its relations use $k$), recalls
  Baumgartner's term partition ordinal and the three known countable ones
  ($\omega$, $\omega^2$, $\omega^\omega$), reports Darby's announcement [3]
  of a $k$ with
  $\omega^{\omega^{a\cdot\omega}}\not\to(\omega^{\omega^{a\cdot\omega}},k)^2$
  for AI $a\ge1$, and asks, as the first open instance, whether
  $\omega^{\omega^{\omega^\omega}}\to(\omega^{\omega^{\omega^\omega}},m)^2$
  for all $m<\omega$.
- References (pp. 977--978), sixteen items, listed above where the library
  files them.

## Compiled scope

The paper is compiled at statement depth for the one result Problem 118
consumes, Theorem 4.1 (p. 977, paged on
[[set_theory/larson_2000_ordinal_partition_avoiding_pentagrams/theorem_4_1|theorem_4_1]],
with the proof of Lemma 2.10 followed and the box-coordinate placement
recomputed). The relations quoted from Darby, Schipperus, Erdős and Milner
are the paper's citations, not its results, and the positive relation
$\omega^{\omega^2}\to(\omega^{\omega^2},4)^2$ is cited, not proved. Nothing
here is independently reviewed.

**Bears on.** [[../wiki/problems/set_theory/E0118/_index|#118]]: Theorem 4.1
(p. 977) at $\alpha=\omega^2$, an ordinal that is AI but not MI, is
$\omega^{\omega^2}\not\to(\omega^{\omega^2},5)^2$. With the positive
relation $\omega^{\omega^2}\to(\omega^{\omega^2},3)^2$, which the paper
cites to Darby's (1) and Schipperus's (4) (p. 969) and which Schipperus
proves as
[[set_theory/schipperus_2010_countable_partition_ordinals/theorem_28|Theorem 28]],
it answers the problem no at $n=5$, one below the 6 of Darby and
Schipperus. The paper calls this sharp on the strength of
$\omega^{\omega^2}\to(\omega^{\omega^2},4)^2$, which it credits (p. 970) to
Darby and Larson's paper then in preparation and does not prove. The
introduction (p. 970) names the question as Erdős's of 1985, from the list
filed as
[[set_theory/erdos_1987_problems_finite_infinite_graphs/_index|erdos_1987_problems_finite_infinite_graphs]].
The problem was already disproved at $n=6$; the page's status is unchanged.

**Results.**

- [[set_theory/larson_2000_ordinal_partition_avoiding_pentagrams/theorem_4_1|Theorem 4.1]]
  (p. 977): $\omega^\alpha\not\to(\omega^\alpha,5)^2$ for every countable
  $\alpha$ that is additively but not multiplicatively indecomposable,
  witnessed by the graph $\mathscr{G}_\alpha$ on Darby's set $G_\alpha$; at
  $\alpha=\omega^2$, $\omega^{\omega^2}\not\to(\omega^{\omega^2},5)^2$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
