---
name: ramsey_theory/smith_1995_partitions_m_n_sums_products
desc: |
  Smith's 1995 paper on the systems SP_m of sums of m products over increasing
  blocks of a sequence: for each m they are partition regular (Theorem 2.4,
  Corollary 2.5), and for distinct m_1, ..., m_r the positive integers split
  into r cells with SP_{m_i}-systems only in the i-th cell (Theorem 3.17),
  which answers Problem 1198 no.
license: reserved
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T20:45:00Z
---

# ramsey_theory/smith_1995_partitions_m_n_sums_products

[[ramsey_theory/_index|..]]

[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17|theorem_3_17]]: Smith's partition of the positive integers, for distinct m_1, ..., m_r, into
cells A_1, ..., A_r such that a set of sums of m_i products over increasing
blocks of a sequence lies inside a cell only if that cell is A_i; at r = 2,
m_1 = 2, m_2 = 3 it answers Problem 1198 no.

[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_p78|theorem_p78]]: Smith's two-cell statement, announced in the abstract and introduction and
proved as the case r = 2 of Theorem 3.17: for m ≠ n the positive integers
split into two cells, one containing no sum system SP_n of any sequence and
the other no SP_m; at (n, m) = (1, 2) it gives the route to Problem 1198
through the products a_{2i}a_{2i+1}.

***

Gregory L. Smith, *Partitions and ($m$ and $n$) Sums of Products*, J.
Combin. Theory Ser. A **72** (1995), no. 1, 77--94, DOI
10.1016/0097-3165(95)90029-2 (the first page prints "Journal of
Combinatorial Theory, Series A 72, 77--94 (1995)" and does not print the
DOI; the issue month, October 1995, is the Crossref record's); the author at
the Department of Mathematics, Howard University, Washington, D.C.; submitted
by the Managing Editors, received December 2, 1993. Cited as [Sm95] on the
problem page. Of its four references (p. 94), the library files [3] Hindman
1980 as
[[ramsey_theory/hindman_1980_partitions_sums_products_two_counterexamples/_index|hindman_1980_partitions_sums_products_two_counterexamples]];
[1] Bergelson and Hindman (Combin. Probab. Comput., listed as to appear),
[2] Ellis's lectures of 1969 and [4] Hindman, Contemp. Math. 65 (1987), have
no card here. The introduction's "In 1976 Erdös asked" cites no item of the
list; Hindman's paper [3] quotes the same words of Erdős and cites them to
Erdős's 1976 paper, filed as
[[ramsey_theory/erdos_1976_problems_results_combinatorial_number_theory_ii/_index|erdos_1976_problems_results_combinatorial_number_theory_ii]].

The copy read for this card is the publisher's scan of the printed article,
from its open archive: 18 pages, printed pp. 77--94 = PDF pp. 1--18 (printed
p. $n$ is PDF p. $n-76$), 763,325 bytes, whose metadata give the title field
"PII: 0097-3165(95)90029-2", the producer PageGenie PDFGenerator and a
creation date in June 2004, under an OCR text layer that reads most of the
prose and garbles the mathematics. Terms: p. 77 prints "© 1995 Academic
Press, Inc." under the abstract and, at its foot, "0097-3165/95 \$12.00
Copyright © 1995 by Academic Press, Inc. All rights of reproduction in any
form reserved."; no other page prints a notice, and the file prints no terms
of an open archive. The Crossref record of the DOI, read through
<https://api.crossref.org/works/10.1016/0097-3165(95)90029-2> on 2026-12-05,
lists the publisher's text-and-data-mining license
<https://www.elsevier.com/tdm/userlicense/1.0/> from 1 October 1995 and its
open-access user license <https://www.elsevier.com/open-access/userlicense/1.0/>
from 17 July 2013 for the version of record. That user license, read on
2026-12-05, says that users "may access, download, copy, translate, text and
data mine (but may not redistribute, display or adapt) the articles for
non-commercial purposes"; it is not an open license, and every other right
is reserved.

Read status: all eighteen pages were read on the page images, rendered at 300
dpi with enlarged crops where a mark was in doubt, on 2026-12-05. Claims
checked, clause by clause: the abstract and the
introduction with the definition of $SP_n$ (pp. 77--78); Definitions 2.1 and
2.3, Lemma 2.2, Theorem 2.4 and Corollary 2.5 (pp. 78--81); Definitions
3.1--3.3 and Lemmas 3.4--3.15 (pp. 81--91); Theorems 3.16 and 3.17 (pp. 91
and 94); the references (p. 94). Proofs: the proofs of Lemma 2.2, Corollary
2.5 and Theorem 3.17 were followed, the last given Theorem 3.16 and Corollary
2.5; the proofs of Theorem 2.4 and of Theorem 3.16 with Lemmas 3.4--3.15 were
read in full and not checked step by step. Nothing here is independently
reviewed.

## Contents

- Abstract and § 1, Introduction (pp. 77--78, page images). The abstract
  announces that every finite partition of $\mathbb{N}$ has a cell containing
  an $SP_m$-system and that for $m\neq n$ a two-cell partition has no cell
  containing an $SP_n$-system and an $SP_m$-system together. The
  introduction recalls Erdős's 1976 question, a cell and an infinite subset
  all of whose "multilinear expressions... (where each variable occurs only
  once)" lie in that cell, and says that it "was answered in the negative in
  1980 [3] when a counterexample was produced for a weaker assertion", all
  finite products and pairwise sums of an infinite subset in one cell. It
  defines $SP_n(\langle y_t\rangle_{t=1}^\infty)$ for any sequence in
  $\mathbb{N}$ as the sums of $n$ products over finite nonempty blocks of
  indices, each block below the next (p. 77), calls the partition regularity
  of § 2 "a partial affirmative answer to Erdös' question", and announces the
  two-cell statement that § 3 proves (p. 78). Notation: $\mathbb{N}$ is the
  set of positive integers, $(\beta\mathbb{N},+)$ and
  $(\beta\mathbb{N},\cdot)$ are compact left topological semigroups, and a set
  is monochrome when it lies in one cell (p. 78).
- § 2, Partition regularity of increasing sums of products (pp. 78--81, page
  images). Product subsystems (Definition 2.1: products over consecutive
  increasing blocks) and Lemma 2.2 (they compose, and pass to a smaller
  $SP_r$-system); the $n$-fold sum $\sigma_n(q)$ of an ultrafilter
  (Definition 2.3). Theorem 2.4 (p. 79): for any finite partition, any $r$
  and any sequence there is a product subsystem whose $SP_r$-system is
  monochrome; the case $r=1$ is cited to Bergelson and Hindman [1, Lemma
  2.1], and the proof for $r>1$ uses a multiplicative idempotent in
  $\bigcap_j\overline{FP(\langle y_t\rangle_{t=j}^\infty)}$ (from [4, Lemma
  2.4] and [2, Corollary 2.10]). Corollary 2.5 (p. 80): the $SP_r$-systems
  are partition regular.
- § 3, Distinguishing $SP_m$ from $SP_n$ (pp. 81--94, page images). For
  $m>n$ a prime $p$ and $k$ with $p^k\mid m$, $p^k\nmid n$ and
  $p^{k+1}\nmid m$ (p. 81); five bands $A_0,\ldots,A_4$ of size relative to
  the powers $p^{j/2}$ (Definition 3.1); the base-$p$ digit functions $a$,
  $b$, $c$, $d$, $l$ and $\lambda$ (Definition 3.2); the sets $D$, $L_1$,
  $L_2$ and $E$ and the finite partition $\mathbb{P}$ (Definition 3.3,
  p. 82). Lemmas 3.4--3.15 (pp. 82--91); the sentence before Lemma 3.7
  (p. 86) presents "several lemmas based on similar lemmas in [3]", Hindman's
  1980 paper. Theorem 3.16
  (p. 91): no $SP_n(\langle x_t\rangle)\cup SP_m(\langle y_t\rangle)$ is
  monochrome for $\mathbb{P}$, proved in nine cases (pp. 91--94). Theorem
  3.17 (p. 94): for distinct $m_1,\ldots,m_r$ a partition into
  $A_1,\ldots,A_r$ in which an $SP_{m_i}$-system lies in a cell only if the
  cell is $A_i$.
- References (p. 94), four items, listed above where the library files them.

Filing observations, from the page images: Theorem 3.17 prints the union as
"$\mathbb{N}=\bigcup_{j=1}^rA_i$" [sic], which its proof writes
$\bigcup_{i=1}^rA_i$; the opening of § 3 (p. 81) and Case 1 of the proof of
Theorem 3.16 (p. 91) print "$SP(\langle y_t\rangle_{t=1}^\infty)$" [sic]
without the index $n$, and Case 2 (p. 93) prints
"$SP(\langle x_t\rangle_{t=1}^\infty)$" [sic] without the index $m$;
Theorem 3.16 attaches $SP_n$ to $\langle x_t\rangle$ and $SP_m$ to
$\langle y_t\rangle$, while Lemma 3.13 and the proof attach them the other
way, which changes nothing since both sequences are arbitrary; Case 4 of that proof cites "Lemma 13.14(a)" [sic]
for Lemma 3.14(a) (p. 94); and the proof of Lemma 3.13 says "divisible by
$k+1$" [sic] where the next sentence has $p^{k+1}$ (p. 89). The result pages
keep what they quote as printed.

## Compiled scope

The paper is compiled at statement depth for the two results Problem 1198
consumes: Theorem 3.17 (p. 94), paged on
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17|theorem_3_17]]
with its proof followed given Theorem 3.16 and Corollary 2.5, and its case
$r=2$, the two-cell statement of the introduction (p. 78), paged on
[[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_p78|theorem_p78]].
Theorem 2.4, Corollary 2.5 and Theorem 3.16 are described above and have no
pages. Nothing here is independently reviewed.

**Bears on.** [[../wiki/problems/ramsey_theory/E1198/_index|#1198]]: Theorem
3.17 (p. 94) with $r=2$, $m_1=2$ and $m_2=3$ gives a two-coloring of
$\mathbb{N}$ in which no class contains both $SP_2(\langle a_t\rangle)$ and
$SP_3(\langle a_t\rangle)$ for an infinite $A=\{a_1<a_2<\cdots\}$; both
systems consist of multilinear expressions of $A$ other than single terms, so
no infinite $A$ has all its multilinear expressions in one class. The
two-cell statement at $(n,m)=(1,2)$ gives the same through the products
$a_{2i}a_{2i+1}$. Both deductions are the erdosproblems.com thread's and are
written out on the problem page. The paper itself states the 1976 form of the
question and says that Hindman's 1980 counterexample answered it (p. 77).

**Results.**

- [[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_3_17|Theorem 3.17]]
  (p. 94): for distinct $m_1,\ldots,m_r\in\mathbb{N}$ a partition
  $\mathbb{N}=A_1\cup\cdots\cup A_r$ such that an
  $SP_{m_i}(\langle x_t\rangle)$ contained in $A_j$ forces $i=j$.
- [[ramsey_theory/smith_1995_partitions_m_n_sums_products/theorem_p78|Two-cell statement]]
  (p. 78): for $m\neq n$ a two-cell partition with no $SP_n$-system in one
  cell and no $SP_m$-system in the other, the case $r=2$ of Theorem 3.17.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
No transcription of the work is made: its terms are reserved, and the
result pages of this card restate each theorem that a claim or a page uses,
checked against the print.
