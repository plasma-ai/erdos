---
name: problems/additive_combinatorics/E0475/claims/2026_03_21_costa_della_fiore_fontana_vena
title: Costa, Della Fiore, Fontana and Vena's sizes up to twenty
desc: |
  Costa, Della Fiore, Fontana and Vena claim, by a recursive computer search,
  that every set of at most twenty nonzero elements of an abelian group, and
  every zero-sum set of at most twenty-two, is sequenceable. The search, as
  reported, omits branches of its case split and closes branches by rational
  certificates, so it does not establish the claim.
authors:
- Simone Costa
- Stefano Della Fiore
- Mattia Fontana
- Lluís Vena
status: claimed
claim: proved
scope: partial
published: 2026-03-21
submitted: null
links:
- url: https://arxiv.org/abs/2603.20961
  kind: preprint
  date: 2026-03-21
- url: https://doi.org/10.5281/zenodo.18997904
  kind: code
  date: 2026-03-13
created: 2026-10-29T15:20:00Z
updated: 2026-11-29T01:05:10Z
---

***

**Claim.** Theorems 1.4 and 1.5 of S. Costa, S. Della Fiore, M. Fontana and
L. Vena, *Graham conjecture on small sets in abelian groups*, arXiv:2603.20961
(v1 of 21 March 2026, the first arXiv posting, by which this page is dated):
in every abelian group $G$, every
$A\subseteq G\setminus\{0\}$ with $|A|\le20$ is sequenceable, and so is every
such $A$ with $|A|\le22$ whose elements sum to $0$. Sequenceable means that
some ordering has pairwise distinct partial sums, none of them $0$ except
possibly the last, which is stronger than the ordering
[[problems/additive_combinatorics/E0475/_index|Problem 475]] asks for.
Theorem 1.6 claims the same for zero-sum sets of size at most $23$ with no
pair $\{x,-x\}$, the CMPP conjecture in that range. The method merges two
elements $x_1,x_2$ with $x_1+x_2\notin A\cup\{0\}$ into one, which the
Recursive Lemma (Corollary 2.5) allows unless $A\cup\{0\}$ is a subgroup, and
a breadth-first computer search (Section 3; Propositions 4.1 and 4.2) is
claimed to show that a sequencing of the merged set lifts to one of $A$. The
paper puts the previous bound for sequenceability in arbitrary abelian groups
at $9$, due to Alspach and Liversidge.

**Covers.** For every prime $p$, the sets of size $t\le20$ and the zero-sum
sets of size $21$ and $22$, once the search is made complete and sound in
$\mathbb F_p$; the sizes $t\le12$ are already covered by
[[problems/additive_combinatorics/E0475/claims/2020_03_12_costa_pellegrini|Costa and Pellegrini]].
Nothing about larger sizes for a fixed prime.

**Depends on.** Nothing in this wiki. When $A\cup\{0\}$ is a subgroup $H$, the
Recursive Lemma uses Theorem 1.2 of Alspach, Kreher and Pastine (Australas.
J. Combin. 67 (2017)), that $H\setminus\{0\}$ is sequenceable. The search is
the code record linked above.

**The search.** Along each branch the search records the binary relations
$\sum_iv_ia_i=0$ that a counterexample would satisfy, and it closes the
branch when $e_i$ (giving $a_i=0$), $e_i-e_j$ (giving $a_i=a_j$) or a vector
excluded by the merged set's sequencing lies in the row span of the recorded
relations over $\mathbb Q$. The
[[research/graham_small_set_search/_index|audit of the search]] finds that,
as Section 3 describes it and as the code record implements it, the search
does not establish the theorems. Its case split omits candidate collisions:
in the zero-sum case it never branches on a long interior block or on its
complement, a prefix together with a suffix; the code record applies the same
length cutoff in the non-zero-sum mode; and a block already recorded is
skipped. Its completeness criterion counts childless branches as closed.
Section 3 says that "clearing denominators" gives the forbidden relation and
that a certificate is a contradiction "independently of the specific abelian
group", but clearing a denominator $d$ gives only $d\,a_i=0$. Ten binary
relations modulo $11$ show that the rank test can conclude $a_1=0$ wrongly,
and in $\mathbb F_p$ a certificate is sound only when $p$ divides none of its
denominators, which the floating-point rank test does not record. That is a
gap in the method: no tree measured in the audit has a terminal node that
closes only rationally. An exact replica of the zero-sum search with the
omitted branches added takes the tree at $n=7$ from $259$ nodes to $1605$,
and at $n=8$ from $809$ to $7239$. A complete search with
exact integer certificates confirms the zero-sum lifting step in every
abelian group up to $k=10$, far short of the sizes claimed. None of this
shows the theorems false.

**Standing.** Pending: an arXiv preprint, v1 the only version on 2026-10-29,
not refereed, and no outside review is known to this corpus. Read depth: the
statements of Theorems 1.4 to 1.6 and all of Section 3 of v1, in the PDF and
in arXiv's HTML rendering, and the whole of `treeSearch.py` in the code record
(doi:10.5281/zenodo.18997905, the only version of the record the paper cites);
the proof of the Recursive Lemma was not checked, and the code was read but
not run.
