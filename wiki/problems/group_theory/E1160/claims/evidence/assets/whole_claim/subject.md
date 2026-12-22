# Problem 1160

Frozen 2026-12-22 03:36:08 UTC from the 2026-12-22 03:23:20 UTC revision.

## wiki/problems/group_theory/E1160/_index.md

**Statement.** Let $g(n)$ denote the number of groups of order $n$. If $n\leq
2^m$ then $g(n)\leq g(2^m)$.

## wiki/problems/group_theory/E1160/claims/2026_12_06_heugh.md

**Claim.** In *A computer-assisted proof of Erdős Problem 1160*,
Aydin Heugh claims that the number $g(n)$ of isomorphism classes of
groups of order $n$ satisfies $g(n)\le g(2^m)$ whenever $n\le2^m$.

**Covers.** This is the full weak inequality in
[[problems/group_theory/E1160/_index|Problem 1160]].

**Depends on.** The records cite the classification of finite simple
groups, the Feit–Thompson theorem and external group data.

## Written theorem

Aydin Heugh, A computer-assisted proof of Erdős Problem 1160, version 5,
[Zenodo 24912759](https://doi.org/10.5281/zenodo.24912759), manuscript
dated 6 December 2026, posted 7 December 2026. Section 1, p. 3.

For every nonnegative integer $m$, the maximum of $g(n)$ over the
positive integers $n \leq 2^m$ equals $g(2^m)$. Here $g(n)$ counts
isomorphism classes of groups of order $n$.
The review also considers order zero. No native ledger rows were
supplied as premises.

## Sources and reading limits

The source list and supplementary readings below identify the materials
supplied on 22 December 2026 UTC, including the cuts and reading limits.
The report records the actual scope of each check. For an unversioned
web source the retrieval date is 22 December 2026 UTC. All code and
catalogue data were supplied as inert text. The print and HTML excerpts
are identified by location and mathematical content.

### Manuscript and supplement

Aydin Heugh, [v5](https://doi.org/10.5281/zenodo.24912759),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- [Erdos_1160_v5_manuscript.pdf](https://zenodo.org/records/24912759/files/Erdos_1160_v5_manuscript.pdf),
  §1 on p. 2 through the references on p. 23. Page 15 starts at
  Appendix A. This selection omits the introduction, commentary
  and disclosure. Both readers had 300 dpi page images and a layout
  text extraction for searching. The images govern the formulas.
- [Erdos-1160-v5-supplement.zip](https://zenodo.org/records/24912759/files/Erdos-1160-v5-supplement.zip),
  all 17 Python files in `certificates/` and `catalogue.g` with
  `arithmetic-replay.txt` and `catalogue-replay.txt`. The selection
  omits the opening docstring of `six_orders.py`, summary success
  lines, directions, commentary and the duplicate summary table.
  The author outputs are comparison data.

The following names omit `certificates/` and `.py`.

| Paper | Programs |
| --- | --- |
| Sections 2–3, Appendix C | initial, binary_counts, check_middle |
| Section 4, Appendices A–C | check_middle, polar |
| Section 5 | growth_linear, prime_finite, prime_audit, direct, early_three, three, three_bridge, three_tail, six_orders |
| Section 6 | actions, composite, cofactor_tail, prime_finite |
| All | verify, plus imported routines across these rows |

The catalogue files concern §§3 and 5 and Appendix E. Input names
in the report refer to these archives and the tagged releases below.
The independent scripts use the supplied text filenames, appending
`.txt` to each SmallGrp member.

### Catalogue inputs

SmallGrp 1.7.0 (Artistic License 2.0) and GAP 4.15.1 (GPL-2.0-or-later)
were supplied as selected source files with their licenses. In addition
to the selections in §§5–6 below, the following files identify the
counting rules and representations.

- SmallGrp `gap/small.gi`, `gap/smlgp1.g` and `small2/smlgp2.g` through
  `small8/smlgp8.g` give the dispatch, layer precedence and counts.
  Use entries 11 and 17 of `NUMBER_SMALL_GROUPS_FUNCS` for layers 3
  and 4. Layers 2 and 5 use the `colN.z` and `smlN.z` lists with
  integer $N$ and the split totals in the layer headers. Layers
  6–8 specify their totals directly.
- GAP `lib/randiso.gi`, `RelatorsCode` and `PcGroupCode` give the
  presentation conventions. The review derives the required quotient
  types independently of the stored presentations and of the
  selection in Heugh's `catalogue.g`.

## Supplementary readings

### 1. Intersections of Sylow subgroups

V. D. Mazurov and V. I. Zenkov,
[Intersections of Sylow subgroups in finite groups](https://www.cambridge.org/core/books/abs/atlas-of-finite-groups-ten-years-on/intersections-of-sylow-subgroups-in-finite-groups/1E962FA7929EC5421299F65C1022C030),
*The Atlas of Finite Groups — Ten Years On*, Cambridge University Press,
1998, pp. 191–197,
[chapter DOI](https://doi.org/10.1017/CBO9780511565830.019).
The Cambridge publisher preview has a Summary defining
$O_p$ and $i_p$, and Theorems 1 [10] and 2 [9] before Preliminary results.

For finite $G$ and prime $p$, write $\mathcal S=\operatorname{Syl}_p(G)$.
The definitions in symbols are

$$
O_p(G)=\bigcap_{P\in\mathcal S} P,\qquad
i_p(G)=\min\{k\ge 1:\exists P_1,\ldots,P_k\in\mathcal S,\quad
\bigcap_{r=1}^kP_r=O_p(G)\}.
$$

- Theorem 1 assumes $G$ simple and nonabelian. For $p\mid |G|$ it
  states $i_p(G)=2$.
- Theorem 2 states $i_p(G)\le3$ for arbitrary finite $G$ and prime $p$.

The supplied HTML started within Theorem 1 at $i_p(G)$ and included
the prime restriction and the body of Theorem 2. The definition and
initial simple hypothesis above were supplied in the reading guide
only. The review also derives the general bound it needs directly.

T. C. Burness and H. Y. Huang,
[On the intersections of nilpotent subgroups in simple groups](https://arxiv.org/pdf/2508.03479v1#page=2),
arXiv:2508.03479v1, §1, p. 1 immediately before Conjecture 1 and p. 2
Theorem 2 (Mazurov and Zenkov [39], 1996). The convention on p. 1
restricts “simple” to nonabelian groups. The supplied excerpt from p. 2
gives the conjugate-intersection form for a Sylow $p$-subgroup $H$ of a finite
simple group $G$, namely $\exists x\in G,\ H\cap H^x=1$.
The [published article](https://doi.org/10.1112/plms.70134) has the
same convention in §1 and restates the result as Theorem 2 [41].
This theorem numbering belongs to Burness and Huang.

### 2. Orders of simple groups

A. Jaikin-Zapirain and L. Pyber,
[Random generation of finite and profinite groups and group enumeration](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n2-p04-p.pdf#page=40),
*Annals of Mathematics* 173 (2011), 769–814,
[DOI](https://doi.org/10.4007/annals.2011.173.2.4). On p. 808, PDF p. 40,
§13, first paragraph of the proof of Corollary 13.2, the authors invoke

$$
\#\{[S]:S\text{ finite, nonabelian and simple},\ |S|=n\}\le2
\quad(n\in\mathbb Z_{>0}).
$$

The supplied excerpt is the clause invoking this bound.
Corollary 13.2 itself concerns a different count.

N. N. Hung and A. Moretó,
[The codegree isomorphism problem for finite simple groups](https://arxiv.org/pdf/2301.00446v2#page=8),
arXiv:2301.00446v2, 25 February 2023, p. 8, §4, paragraph before
Theorem 4.1. They state that nonisomorphic finite
simple groups have equal orders precisely for the following unordered
pairs, up to isomorphism.

- $\{\operatorname{PSL}_4(2),\operatorname{PSL}_3(4)\}$
- $\{\Omega_{2n+1}(q),\operatorname{PSp}_{2n}(q)\}$, $n\ge3$ and
  $q$ an odd prime power.

The excerpt includes the pairs, restrictions and citation but
omits parenthetical order information. The identification
$A_8=L_4(2)$ is from the title field of
[ATLAS v3, A8](https://brauer.maths.qmul.ac.uk/Atlas/v3/alt/A8/).
The theorem cited by Hung and Moretó is Kimmerle, Lyons, Sandling and
Teague, [Composition factors from the group ring and Artin's theorem on
orders of simple groups](https://doi.org/10.1112/plms/s3-60.1.89),
*Proceedings of the London Mathematical Society* (3) 60 (1990), 89–122,
Theorem 5.1. The two items above are scholarly restatements.
The original 1990 text is outside this set.

### 3. Outer automorphisms

S. Kohl, [A bound on the order of the outer automorphism group of a
finite simple group of given
order](https://stefan-kohl.github.io/preprints/outbound.pdf),
author's two-page preprint, undated, PDF metadata dated 11 April 2007,
p. 1, Theorem 1. For a finite simple group $G$
that is nonabelian the displayed bound is
$|\operatorname{Out}(G)|<{}_{2}\!\log |G|$.
The numeral is a left subscript in the original.

S. P. Glasby, C. E. Praeger, K. Rosa and G. Verret,
[Bounding the composition length of primitive permutation groups and
completely reducible linear
groups](https://arxiv.org/pdf/1712.05520v2#page=7),
arXiv:1712.05520v2, 14 March 2018, p. 7, Lemma 2.3, opening hypotheses
and part (b). For finite nonabelian simple $T$ having a proper subgroup
of index $m$, part (b) states $|\operatorname{Out}(T)|\le\log_2|T|$.
Part (a) concerns a different bound and is omitted. The proof attributes
part (b) to [16], the Kohl preprint in the bibliography on p. 22.

### 4. Odd orders

W. Feit and J. G. Thompson,
[Solvability of groups of odd order](https://msp.org/pjm/1963/13-3/pjm-v13-n3-p01-p.pdf#page=2),
*Pacific Journal of Mathematics* 13, no. 3 (1963), chapter I, §1,
p. 775, PDF p. 2, unnumbered Theorem.
The assertion is $\forall G$ finite, $2\nmid |G|\implies G$ is solvable.

### 5. Small Groups Library

H. U. Besche, B. Eick and E. A. O'Brien,
[SmallGrp v1.7.0](https://github.com/gap-packages/smallgrp/tree/v1.7.0).
Paths in the list are relative to the release root of each package.

- [Overview](https://github.com/gap-packages/smallgrp/blob/v1.7.0/doc/overview.xml#L9-L18),
  `doc/overview.xml` lines 9–18 and 60–70. The stated library
  scope covers one representative per isomorphism type at each available
  order, including all positive orders at most 2000 except 1024
  (423,164,062 groups in this range). Lines 60–62 explain the authors'
  cross-checks and disclaim an absolute guarantee.
- [Organisation](https://github.com/gap-packages/smallgrp/blob/v1.7.0/doc/organisation.xml#L13-L55),
  `doc/organisation.xml` lines 13–55 for layers 1–8 and 525–587
  for construction and storage at order 512. The determination section
  gives the total 10,494,213.
- [Order 512](https://github.com/gap-packages/smallgrp/blob/v1.7.0/small7/smlgp7.g#L163-L241),
  `small7/smlgp7.g` lines 163–205 define the inclusive ranges in
  the order first index, last index, rank, $p$-class. See lines 202–203
  for rank seven and 225–241 for the property assignment. Read alongside
  [GAP 4.15.1, RankPGroup](https://github.com/gap-system/gap/blob/v4.15.1/lib/grp.gd#L571-L593),
  `lib/grp.gd` lines 571–593. The specified rank of
  a $p$-group is the least number of generators.
- [Layer 2](https://github.com/gap-packages/smallgrp/blob/v1.7.0/small2/smlgp2.g#L14-L112),
  `small2/smlgp2.g` lines 14–28 and 75–112, includes the split
  file rule and the count 4,725 at order 864. The presentation codes are
  in `small2/sml864.a` and `small2/sml864.b`, corresponding
  to the two blocks indexed by `SMALL_GROUP_LIB[864]`.

B. Eick,
[Computational Group Theory](https://www.mathematik.de/images/DMV/Jahresberichte/Jahresberichte_Archiv/Jahresbericht_03-2005.pdf#page=57),
*Jahresbericht der Deutschen Mathematiker-Vereinigung* 107 (2005),
issue 3, §6.1, p. 165, PDF p. 57. The last sentence of the second
paragraph reports the scope of the explicit constructions.
The reading covers that sentence only.

### 6. Small simple groups

The GAP Group, [GAP v4.15.1](https://github.com/gap-system/gap/tree/v4.15.1).
The cutoff for Appendix E is 2016 inclusive.

- [SimpleGroupsIterator](https://github.com/gap-system/gap/blob/v4.15.1/grp/simple.gd#L71-L99),
  `grp/simple.gd` lines 71–99. The documented iterator ranges over
  the nonabelian simple groups from the specified starting order to the
  specified end, with optional omission of $\operatorname{PSL}_2(q)$.
  The example on lines 88–90 ends at 2000.
- [List and iterator](https://github.com/gap-system/gap/blob/v4.15.1/grp/simple.gi#L15-L21),
  `grp/simple.gi` lines 15–21 and 682–816. Use the initial rows of
  `SIMPLEGPSNONL2`, the separate $L_2$ order and prime-power enumeration,
  the duplicate conventions and the iterator's endpoint rule.
- D. Tubbenhauer,
  [What is… Burnside's theorem?](https://dtubbenhauer.com/slides/representation-theory/18-burnside.pdf#page=4),
  lecture slides, PDF dated 5 May 2022 in its metadata, p. 4, “List of
  finite simple groups”. The supplied table runs through the row for order
  2448.

The readings of the following entries of the *ATLAS of Finite Group
Representations* v3 cover only the title, order and Out fields.
The names $L_d(q)$ denote projective special linear groups.

| Entry | Order | Out as displayed |
| --- | ---: | ---: |
| [A5](https://brauer.maths.qmul.ac.uk/Atlas/v3/alt/A5/) | 60 | $2$ |
| [L2(7)](https://brauer.maths.qmul.ac.uk/Atlas/v3/lin/L27/) | 168 | $2$ |
| [A6](https://brauer.maths.qmul.ac.uk/Atlas/v3/alt/A6/) | 360 | $2^2$ |
| [L2(8)](https://brauer.maths.qmul.ac.uk/Atlas/v3/lin/L28/) | 504 | $3$ |
| [L2(11)](https://brauer.maths.qmul.ac.uk/Atlas/v3/lin/L211/) | 660 | $2$ |
| [L2(13)](https://brauer.maths.qmul.ac.uk/Atlas/v3/lin/L213/) | 1092 | $2$ |

## Other locators supplied

The initial source list also gave the following references. These
were locators only, unread in the review. See the report's direct
derivations of the facts used. Earlier asymptotic results mentioned
on p. 2 of the manuscript are background.

- For Burnside's two-prime theorem see Conrad,
  [Subgroup series I](https://kconrad.math.uconn.edu/blurbs/grouptheory/subgpseries1.pdf),
  Theorem 5.28. For the normal complement theorem see Lassueur,
  [Cohomology of Groups](https://classueur.github.io/maths/teaching/skripte/COHOM_SS21.pdf),
  Theorem 32.4.
- Milne, [Group Theory v4.01](https://www.jmilne.org/math/CourseNotes/GT.pdf),
  Theorems 3.21 and 6.31 and Remark 6.33 on coprime extensions and
  direct products. Conrad,
  [Generating sets](https://kconrad.math.uconn.edu/blurbs/grouptheory/genset.pdf),
  Theorem 6.12, on finite $p$-groups.
- Etingof et al., [arXiv:0901.0827v5](https://arxiv.org/pdf/0901.0827v5),
  section 2.8, Theorem 2.19 on decomposition of representations.
- Craven,
  [Finite Group Theory, Michaelmas 2010](https://web.mat.bham.ac.uk/D.A.Craven/docs/lectures/finitegroups2010.pdf),
  Theorems 2.11 and 2.13 on the Fitting subgroup and its centralizer.
  Gill, [arXiv:0903.3302v5](https://arxiv.org/pdf/0903.3302v5#page=9),
  p. 9, the statement attributed to Burnside about the action of
  automorphisms on a Frattini quotient. Hall,
  [Classical Groups and Geometry](https://users.math.msu.edu/users/halljo/classes/MTH913_S15/cgg_2015-01-08.pdf#page=22),
  p. 16, Lemma 2.13, on three subgroups.
- Osterlund,
  [doctoral thesis, chapter 1](https://www-users.cse.umn.edu/~webb/PhDStudents/OsterlundThesis.pdf#page=7),
  Lemmas 1.2 and 1.3 on modular group algebras of finite $p$-groups
  and Nakayama's lemma.
- Brown, Cohomology of Groups, 1982, chapters IV and VII. For
  statements of the extension classification, long exact sequence,
  five-term sequence, restriction and corestriction and the group
  extension spectral sequence, see also Brookes, notes by Tomczak,
  [Group Cohomology, Lent 2023](https://math.berkeley.edu/~ltomczak/notes/Lent2023/GrpCohom_Notes.pdf),
  Theorem 2.3, Proposition 3.1, Theorem 3.3, Lemma 3.9 and section 5.
  For the mod-two product rule see Berkove and Rahm,
  [arXiv:1507.06144v2](https://arxiv.org/pdf/1507.06144v2#page=4),
  p. 4, Remark 1.
- Aksu and Green, [arXiv:0809.4425v1](https://arxiv.org/pdf/0809.4425v1),
  pp. 2–3, the elementary abelian cohomology rings stated before
  Theorem 1.1 and before Lemma 2.2. For quadratic form types see
  Bachoc, Serra and Zémor,
  [arXiv:1501.00602v2](https://arxiv.org/pdf/1501.00602v2#page=16),
  p. 16, the rank definition and Proposition 22 with the field set to
  $\mathbb F_2$.
