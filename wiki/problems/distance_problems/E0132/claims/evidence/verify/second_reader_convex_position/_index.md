---
name: problems/distance_problems/E0132/claims/evidence/verify/second_reader_convex_position
title: A second reader's examination of rarity in convex position
desc: |
  A second reader examined on 2026-12-05 Plasma AI's two results on Problem
  132 in convex position: Result 1, divergence for sets covered up to a few
  points by boundedly many sets in strictly convex position, stands after
  repairs to the proof of Theorem 1.6 of Mansfield and Passant that it uses,
  and Result 2, the rate for such covers, stands.
created: 2026-12-05T05:08:43Z
updated: 2026-12-05T05:08:43Z
---

# A second reader's examination of rarity in convex position

[[problems/distance_problems/E0132/claims/evidence/verify/_index|..]]

[[problems/distance_problems/E0132/claims/evidence/verify/second_reader_convex_position/report|report]]: The report of 2026-12-05 of a second reader on Plasma AI's two results on
Problem 132 in convex position: Result 1 repaired, with repairs to the proof
of Theorem 1.6 of Mansfield and Passant that it uses, and Result 2 stands.

***

**What was examined.** The two results on convex position recorded as Results
1 and 2 on
[[problems/distance_problems/E0132/claims/2026_10_19_plasma_ai|Plasma AI's claim page]],
where they are stated in full. Result 1: for every integer $K\ge0$ and every
integer $L\ge1$ there are $\delta>0$ and $n_0$ such that every set $A$ of
$n\ge n_0$ planar points, all but at most $\delta n$ of them covered by at
most $L$ subsets of $A$ in strictly convex position, has $R(A)>K$, where
$R(A)$ counts the distances occurring between one and $n$ pairs of $A$; with
its three consequences for sequences. Result 2: an absolute $c>0$ with

$$R(A)+1\ \ge\ c\,\frac{n^{1/64}}{L^{7/8}\lambda^{1/8}},\qquad
\lambda=\log(2n),$$

for every $n\ge1$ and every set of $n$ points covered by at most $L$ such
subsets, and its variant with $b$ points left uncovered, displays (2) and (10)
of `wiki/research/erdos_132/quantitative_short_incidence.md`. The proofs
examined are in these files of `wiki/research/erdos_132/`, at the line ranges
the report gives: for Result 1, `motion_incidence.md` lines 102--136,
`short_incident_inverse.md` lines 61--307 and `circle_incidence.md` lines
54--476; for Result 2, also `moving_frames.md` lines 31--97,
`quantitative_short_incidence.md` lines 42--205, `weighted_circle_energy.md`
lines 14--164 and `layers_and_obstructions.md` lines 74--77. The examination
was made on 2026-12-05.

[The entry put to the reader](../../assets/second_reader_convex_position/entry.md.txt)
is kept as it was put, with the two edits listed below. The reader received it
below an eleven-line heading that listed the two supplied papers and its
working instructions; that heading is not filed, so the report's line numbers
in the entry are eleven more than the filed copy's: its lines 63--64 and
217--219 are lines 52--53 and 206--208 here.

**Who read it.** A second reader: GPT-6.2 Astra at reasoning effort max, in a
fresh context on 2026-12-05 that could read only this repository's checkout,
the entry and the two papers supplied with it (Mansfield and Passant,
arXiv:2206.09740v2, and Petridis, arXiv:1101.3507v3), with no network. It
wrote and ran three programs of its own. It is one reader's examination: not
a graded review and not a sign-off, and it confers no tier. The claim is
`claimed` until Plasma AI signs off.

**The verdict.** The report's first line is "VERDICT: REPAIRED STANDS", one
word per result in order: REPAIRED for Result 1, which "stands after the
repairs you write out", as its assignment defines the word, and STANDS for
Result 2. Finding 1 says where the repairs lie: "Result 1 needs repairs to the
proof of this implication. Result 2 uses two estimates from the paper directly
and does not need Theorem 1.6." Finding 7 ends: "The uniform claim and all
three sequence claims follow independently of Result 2." Finding 14 ends: "The
`STANDS` verdict is for displays (2) and (10)." Findings 4 to 14 check the
steps of the research notes for both results, with explicit constants; the
repairs the report writes out are to the paper's proof, not to the notes.

**What the report found on the paper's printed proof.** Finding 1: "The paper
defines “\(k\)-rich” by equality. Lemma 3.1, Corollary 3.2 and the proof of
Proposition 4.3 use \(\nu(g)\ge k\). The proof supports **at least**
\(C_1N\) distinct motions with **at least** \(C_2N\) overlaps, with constants
depending only on \(C_1,C_2\)." Finding 2, headed "Two counting steps need
repair": "The change of variables on p. 8 prints equality between the
common-source sum and the quotient sum. It drops \(g^{-1}p'\in P\)." and "The
identification of the Hölder factor \(\sum_{u\in SS^{-1}}\nu(u)^3\) with
triangle energy on p. 8 is wrong." Its repaired bound "replaces the invocation
of Lemma 3.1 in the required linear-size range." Finding 3: "**Proposition
5.2's directed-edge count is wrong as an exact lower bound.**" Finding 3 also
says that "Proposition 4.3 prints richness fraction cubed in its first
conclusion and proves the stronger square, consistent since the fraction is at
most one", and, of leaving out one match for each motion of a coset of
rotations, "This restriction also fixes the zero-numerator issue in the ratio
calculation on pp. 11–12", a calculation of the multiplicative-energy bound;
and it reads the line alternative of Section 5.2, which Result 1 does not use,
with remarks of its own, ending "This verifies the dependency through §5.3."
The repairs are written out in findings 2 and 3. A second record,
[[problems/distance_problems/E0132/claims/evidence/verify/second_reader_theorem_repairs/_index|second_reader_theorem_repairs]],
examines the three repairs alone against the paper.

**What may be said.** The report's section "Statements the corpus may file"
gives both results with their quantifiers, as the claim page states them, and
for one set in strictly convex position $R(A)\ge c'n^{1/64}\lambda^{-1/8}$ for
every $n\ge2$. It calls them "partial answers to the second question of
Problem 132".

**What may not be said.** A bound on $R(A)$ alone at $n=1$: "The singleton
\(A=\{(0,0)\}\) disproves a uniform positive lower bound on **\(R\)** alone at
\(n=1\)." A rate for arbitrary sets or a matching bound for convex ones: "The
proofs give no rate for unrestricted planar sets and no matching upper bound
on convex sets." Polynomial growth with points left out: "With exceptions,
the guaranteed minimum can grow more slowly than every positive power of
\(n\), for instance when \(b=\lfloor n/\log n\rfloor\)." Novelty: "A novelty
or priority claim would require separate evidence." Nor an explicit $c$: "The
cited motion theorems leave their absolute constants unspecified."

**What the reader did not check.** In the report's words: "I used Guth–Katz
Proposition 2.5, the affine-group energy theorem and Altman's theorem as
published inputs. I did not reprove them, Bézout's theorem, or the two
additive structure theorems used only in Mansfield–Passant's line alternative.
I did not compare the journal version of Mansfield–Passant with the supplied
v2, independently inspect Pach–de Zeeuw v4, audit the patch-radius claim at
lines 207–215, or perform a literature search or formal verification. The
finite tests do not determine optimal constants."

**The notes since the examination.** Finding 12 states the rich-motion
inequality (3) for "a finite **set** of \(s\) distinct direct motions"; read
for a family that repeats a motion, the inequality fails, as the identity
repeated $m^2$ times on a polygon with no four vertices on a circle shows.
Line 45 of `quantitative_short_incidence.md`, within the lines 42--71 that
finding 12 cites, read "a finite family $S$" when the reader read it and now
reads "a finite set $S$"; nothing else in the note changed. Line 195 of
`circle_incidence.md`, within the lines 192--198 whose citation the report
finds dispensable, cites "Theorem 2.1 of Pach--de Zeeuw" and links a copy of
their paper on an author's page that this repository does not hold. In
arXiv:1308.0177v4 the incidence theorem of Pach and Sharir is Theorem 2.3 and
Theorem 2.1 is Bézout's inequality, as the entry says and as Plasma AI checked
in that version on 2026-12-05; the numbering of the linked copy was not
checked, so that line is unchanged.

**The programs** `util/check_geometry.py`, `util/check_circles.py` and
`util/check_bounds.py` are the reader's own, copied byte for byte. They use
only Python's standard library and exact arithmetic, and read and write no
file. They were not executed for this filing, and they are not entry points
of this repository's evidence command.

**Edits at filing.** In [the report](report.md), page metadata and the
separator after it are added, and twelve references are replaced; no
statement, check, date or verdict changed:

- the two links to the papers supplied with the entry (Mansfield and Passant,
  Petridis) became plain text naming each as "the paper supplied with the
  entry" and saying that no file of it is held;
- the two mentions of the entry by the file name under which the reader
  received it became "the entry put to the reader", keeping their line numbers;
- the two links to library files that are not held (a transcription of Guth
  and Katz's published paper and the PDF of Altman's paper) became plain text
  saying that no file of the paper is held;
- the two links to research notes by a local file path became their repository
  paths with the line number;
- the three links to the programs name `util/`;
- the link to the reader's working copy of the report became "Working copy of
  this report: not held".

In [the entry](../../assets/second_reader_convex_position/entry.md.txt), which
carries no local path, two phrases are changed: one that said the PDF of
Altman's paper is beside its card now says that no file of the paper is held,
and the opening words of the sentence on how an earlier account describes the
result now read "An earlier account describes".
