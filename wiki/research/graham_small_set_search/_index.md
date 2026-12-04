---
name: research/graham_small_set_search
title: Gaps in a small-set sequencing search
desc: |
  An audit of the computer search behind the claimed sizes up to twenty
  for Graham's problem in abelian groups: omitted branches, skipped
  recorded collisions, childless branches counted as closed and rational
  certificates, with exact replica measurements and a complete search
  that confirms the zero-sum lifting step up to size ten.
tags: []
sources: []
problems:
- 475
created: 2026-10-29T16:09:03Z
updated: 2026-12-04T01:54:30Z
---

# Gaps in a small-set sequencing search

[[research/_index|..]]

[[research/graham_small_set_search/complete_search|complete_search]]: A search with exact integer certificates that branches on every short
cyclic arc of an ordering with no arc forced to vanish. It confirms the
zero-sum lifting step of the small-set sequencing argument in every
abelian group up to size ten.

[[research/graham_small_set_search/evidence/_index|evidence/]]: Exact checks of the characteristic-eleven witness, of a replica of the
published search with and without its omitted branches, and of the
complete search for the zero-sum lifting step up to size ten.

[[research/graham_small_set_search/rational_certificates|rational_certificates]]: An exact characteristic-eleven witness against transferring rational
row-span certificates of zero-sum relations to finite abelian groups.

***

This page audits the computer search of S. Costa, S. Della Fiore, M. Fontana
and L. Vena, *Graham conjecture on small sets in abelian groups*,
[arXiv:2603.20961v1](https://arxiv.org/abs/2603.20961v1), whose claim is
recorded on
[[problems/additive_combinatorics/E0475/claims/2026_03_21_costa_della_fiore_fontana_vena|its
claim page]] for [[problems/additive_combinatorics/E0475/_index|Problem 475]].
It is author-recorded work, not an independent review, and it reaches no
verdict on the truth of the source's theorems. It shows that the search, as
the source describes it and as its code record implements it, does not
establish them, and how far a complete search reaches.

## The search as reported

Theorems 1.4 to 1.6 rest on Propositions 4.1 and 4.2, which lift a sequencing
of $A'=(A\setminus\{a_1,a_2\})\cup\{a_1+a_2\}$ to one of $A$. Section 3 argues
each lifting step by contradiction. A node holds an ordering of $A$ and the
binary relations recorded so far, each saying that a block of consecutive
positions sums to zero. The children of a node are the blocks $[i,j]$ of its
ordering with $j-i\le\lfloor k/2\rfloor$ in the zero-sum case, and every block
but the whole ordering otherwise. A block whose vector is already recorded is
skipped, and a child records its block and swaps one element at the block's
boundary. A node is terminal when some $e_i$, some $e_i-e_j$ or a block that
the merged set's sequencing keeps nonzero lies in the row span over
$\mathbb Q$ of the recorded relations, tested by comparing ranks from
`numpy.linalg.matrix_rank`. The search counts as complete when every branch
ends at a terminal certificate or has no children.

## Gaps

1. **Omitted branches.** A counterexample's ordering has some zero-sum block,
   and a complete case split must branch on every candidate. In the zero-sum
   case a long interior block is zero-sum exactly when its complement, a
   prefix together with a suffix, is, and the search branches on neither. The
   code record applies the same cutoff $j-i\le\lfloor n/2\rfloor$ in its
   non-zero-sum mode too, where the source's text excludes only the whole
   ordering.
2. **Recorded blocks skipped.** When a node's ordering contains a block
   already recorded as zero-sum, a counterexample whose only collision in that
   ordering is that block follows no child.
3. **Childless branches counted as closed.** A childless node has derived
   nothing that contradicts the counterexample.
4. **Rational certificates.** Membership in the rational row span gives only
   $d\,(u\cdot a)=0$ for some denominator $d$. That is no contradiction in a
   group with torsion, nor in $\mathbb F_p$ when $p\mid d$;
   [[research/graham_small_set_search/rational_certificates|the witness]]
   gives ten relations modulo $11$ from which the rank test concludes $a_1=0$
   wrongly. This is a gap in the method: no measured tree below has a node
   that closes only this way.
5. **Numerics and termination.** The rank test runs in floating point, and the
   code record's breadth-first loop stops at a node cap without checking that
   its queue is empty, so its output does not by itself distinguish a
   finished search from a truncated one.

## Measurements

An exact replica of the zero-sum mode of the code record, with its rules
unchanged and exact rational and integer span tests, runs to exhaustion with
these counts:

| $n$ | nodes | terminal | nodes skipping a recorded block | depth |
|---|---|---|---|---|
| 5 | 34 | 29 | 2 | 3 |
| 6 | 126 | 115 | 7 | 3 |
| 7 | 259 | 241 | 12 | 4 |
| 8 | 809 | 771 | 28 | 4 |
| 9 | 1491 | 1432 | 44 | 5 |
| 10 | 4174 | 4052 | 97 | 5 |
| 11 | 7331 | 7144 | 150 | 5 |
| 12 | 18462 | 18094 | 307 | 6 |
| 13 | 32351 | 31775 | 482 | 6 |

No node is childless and no terminal node closes only by a rational
certificate, so at these sizes gaps 3 and 4 do not arise in the published
tree, while gap 2 does. The wrap-around branches that the published rules
omit are a prefix together with a suffix of total size at most
$\lceil n/2\rceil-2$; a larger one is the complement of a block the search
already branches on. Adding only those, with every other rule unchanged,
leaves the tree at $n=6$ as it is, since no such branch exists there, and
enlarges it from $259$ and $809$ nodes at $n=7$ and $n=8$ to these:

| $n$ | nodes | terminal | depth |
|---|---|---|---|
| 6 | 126 | 115 | 3 |
| 7 | 1605 | 1497 | 5 |
| 8 | 7239 | 6906 | 6 |

The omitted branches make the tree about six and nine times larger at these
two sizes. No terminal node of these trees closes only by a rational
certificate either. Here a node closes only rationally when no certificate
vector lies in the integer span of its relations together with the all-ones
relation, which every zero-sum set satisfies. So gap 4 is shown by the
witness modulo $11$ and is not observed in any measured tree.
The replica covers only the zero-sum mode as the code record implements
it; the record does not specify the $k-1$ cases of the non-zero-sum mode.

## A complete search

The [[research/graham_small_set_search/complete_search|complete search]]
closes all five gaps for the zero-sum lifting step. It uses exact integer
certificates, branches on every short cyclic arc of the chosen ordering, and
chooses an ordering with no proper arc already forced to vanish. It refutes
every counterexample for $k\le10$ in every abelian group. Its node count grew
by factors of $5.8$, $8.8$, $9.2$ and $14.3$ from one size to the next, so the
sizes the source claims, up to $22$ and $23$, are out of its reach, and the
non-zero-sum step is not implemented.

## Standing

The source's search, as reported, does not establish Theorems 1.4 to 1.6. For
Problem 475 the sizes $t\le12$ remain the range known at every prime. A repair
needs a complete case split with certificates valid in the group in question,
and either a search far smaller than the complete search here or a structural
argument.

## Verification

The theorem statements and Section 3 of the source's v1 were read in the PDF
and in arXiv's HTML rendering. The search code `treeSearch.py` of its code
record ([doi:10.5281/zenodo.18997905](https://zenodo.org/records/18997905), the
only version of the record doi:10.5281/zenodo.18997904 that the source cites)
was read in full and was not run. The replica and the complete search are this
page's own implementations, from the source's description and the code record's
rules. [The entry point](evidence/main.py) checks the witness, the
measurements above and the complete search's results.
