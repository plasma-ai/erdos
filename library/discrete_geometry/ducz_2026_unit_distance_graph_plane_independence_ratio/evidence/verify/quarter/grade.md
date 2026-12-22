---
name: discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/grade
title: "Grade of the whole-proof review of Problem 1070, quarter question"
desc: |
  The independent grader gave PASS to all three refutation-failed verdicts on
  22 December 2026.
created: 2026-12-22T03:58:19Z
updated: 2026-12-22T03:58:19Z
---

# Grade of the whole-proof review of Problem 1070, quarter question

***

**PASS** for each part, in the following order.

| Subject | Grade | Accepted verdict |
| --- | --- | --- |
| Dúcz and Varga, Lemma 1 and the finite certificate calculation | PASS | refutation-failed |
| Dúcz and Varga, Theorem 1 and the absolute approximation by finite unions | PASS | refutation-failed |
| Negative answer to the quarter question, all large orders and the limsup bound | PASS | refutation-failed |

## Record and independence

Graded 2026-12-22 UTC by a fresh independent GPT-6 mathematical grader.
I had no role in the authorship, calculation or review. I examined the
final `report.md` of 2026-12-22 03:52:26 UTC and its `independent.py`
against `verification.md` and the extraction `subject.md` frozen
2026-12-22 03:43:54 UTC, `quarter.py` and the supplied `data/`. These
files are [the report](report.md), the
[reviewer's check](util/independent.py),
[the contract](../../../../../../docs/verification.md) and the
[reviewed inputs](../../assets/quarter/subject.md), including the
program and numerical files beside that record. My assignment and
reading were confined to this packet. I saw no earlier review, advocacy or other
research context.

The GPT-6 reviewer records a separate fresh refutation assignment,
actual reading, unchanged extraction, exclusions and no exposure. I
found no evidence of contamination. The report covers each proposition,
the conventions and quantifiers, the three vulnerable deductions, concrete
attacks, all canonical and named checklist items and the Erdos checklist,
premise scope, reproducibility and separate verdicts. I found no consumed
native L-claim in the proof or consequences. The order above respects
the only internal dependencies.

## Mathematical and computational grounds

**Lemma 1.** I checked the Moser expansion, both added points and the
two field reductions. With $r=\sqrt{33}$ the norm of $(415+79r)/24$
to the rationals is $-527/9$. It cannot become a square on adjoining
$\sqrt5$ to $\mathbb Q(r)$, since the only candidates in the base field
are squares or five times squares. This validates coefficient comparison
in the real basis. Multiplying the new radical by $i\sqrt3$ gives
$t=\eta$ with $t^4+415t^2/4-527=0$. The complex basis has degree 16
as claimed. The independent reconstruction uses the source matrix
and checks all 27 base entries. The 51 edges include exactly the two
claimed new edges to $v_3$. The source's description of new congruences
excludes unit pairs only in the sense that their aggregates vanish.

Repeated positions cannot hide a nonbijective comparison. Zero distance
detects precisely the repetitions. The independent search retains all
possible next images consistent with the earlier pairs, and its pruning
can lose only equal supports. Thus connectivity in the comparison forest
suffices for all geometric constraints. Merely checking the supplied
rows would already suffice for the bound. The singleton normalization
is justified by common scaling. Multiplying the nonnegative slacks by
the coloring weights cancels every signed comparison and leaves
$D\sum_I x_I-N a(\{p\})$, where $a(\{p\})\ge1$. This checks the dual
sign and the direction of the inequality.

I inspected both programs and reran all ten invocations in the report
with Python 3.14.7, absolute paths and `-B`, including `-O` on controls.
The scripts resolve inputs from their own paths and use explicit checks.
The path and bytecode options do not change the mathematics. No result
was read from a cache. Joining two exhaustive half-mask lists and
transforming sums over the downward-closed family avoids dependence on
the first program's recursive enumeration of independent extensions.
The size distributions, map counts, 16,859 rows and 498,168 inequalities
reproduced. Both programs gave the unique zero at 287928988 and minimum
13 among sets containing $p$ at 71905413. The strict margin is
$10000N-40007D=162349874$. The mask failures at row 0, wrong isometry
at row 33, accepted increase by 13, negative slack at 14, both failures
upon adding $D$ and rejection upon subtracting 16,235 matched the
reported results and exit statuses.

**Theorem 1.** I checked the finite right Følner argument through the
translation and orthogonal group extensions. The kernel correction
$r_a t r_{a\pi(t)}^{-1}$ multiplies on the right, as required. Restriction
keeps empty images and preserves weight even for overlapping copies.
For nonempty shapes the unmatched terms on each side after cancellation
lie in $[0,1]$ and have equal counts. The absolute difference is bounded
by the one-sided boundary fraction, including when that fraction is zero.
Compactness on the fixed 29 points gives a finite $X$ with
$\chi_f(X)>g-\varepsilon$, where $g=\chi_{gf}(G_{29})$.

The report correctly identifies the faulty aggregate sum, exceptional
indices and empty-set translation count in [17]. In the translation step
only $X-B$ is counted. Each vertex has exactly $|B|$ preimages. For a
maximum independent $B$ in $A_m+X$, the inclusion
$X-B\subseteq A_{m+2k}$ and $|A_m+X|\ge |A_m|$ give the stated ratio
bound at fixed rank and coordinate bound. This alone controls only one
side. If the resulting ratio falls below $1/g$, adding separated copies
of the 29 points crosses $1/g$ because $15/29>1/g$. Starting with enough
copies makes the crossing error arbitrarily small. This proves absolute
approximation without assuming attainment or existence on both sides.

**Application.** A finite graph of ratio $r<1/4$ gives a strict
counterexample at its own order $M$. The exact remainder cost
$(1-r)(n\bmod M)$ is bounded for this fixed graph, giving eventual
strict failure. Taking the limsup before varying the graph gives
$\limsup f(n)/n\le 1/g<10000/40007$. No uniform order bound is used.

## Limits

This accepts the scoped mathematical reconstruction with the source
qualifications in `report.md`. I checked the supplied excerpts and
data, including the interfaces of arXiv:2606.28157v1 and
arXiv:2311.10069v4. The needed regularization and group arguments are
proved directly. I did not authenticate upstream copies, inspect live
standing or verify archival placement. Reproduction requires retaining
`subject.md` with the matrix, both programs and both numerical text
files. This grade confers no formal verification and makes no separate
native tier assertion. It covers no full estimate of $f(n)$, optimality
calculation, smallest witness, other corollary or formal proof.
