---
name: additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases
desc: |
  Gives criteria, a representation count tending to infinity plus two
  independence conditions on the summands, under which an asymptotic basis of
  order k contains a minimal one, and shows that the Erdos-Tetali random basis
  with about log n representations meets them.
license: unstated
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases

[[additive_bases/_index|..]]

[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|theorem_1]]: Erdős, Nathanson and Tetali's criterion: if a set A of positive integers has
r_A(n) tending to infinity, each a in A lies in boundedly many
representations of each n, and distinct n share boundedly many summands,
then A contains a minimal and an aleph-zero-minimal asymptotic basis of
order k.

[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_3|theorem_3]]: Erdős, Nathanson and Tetali's theorem that the strict asymptotic basis S of
order k built at random by Erdős and Tetali, with about log n strict
representations of each n, contains minimal and aleph-zero-minimal
asymptotic bases of order k, both ordinary and strict.

***

P. Erdős, M. B. Nathanson and P. Tetali, Independence of solution sets and
minimal asymptotic bases. Acta Arith. 69 (1995), no. 3, 243--258, DOI
10.4064/aa-69-3-243-258 (MR 96e:11014; Zentralblatt 0828.11006). The version
read for this card is the preprint, DIMACS Technical Report 94-3 (January
1994): a title page, an abstract page and 16 numbered pages. The page numbers
below are the report's; the journal version was not read, so its pages are not
given here.

Here $A$ is a set of positive integers and $k\ge2$. $r_A(n)$ counts the
representations $n=a_1+\cdots+a_k$ with $a_1\le\cdots\le a_k$ in $A$, and
$r'_A(n)$ the strict ones, with $a_1<\cdots<a_k$; $A$ is an asymptotic basis
(strict asymptotic basis) of order $k$ when $r_A(n)>0$ ($r'_A(n)>0$) for all
large $n$. Such a basis is minimal when the removal of any one element leaves a
set that is not a basis of the same kind, and $\aleph_0$-minimal when removing
any finite subset leaves a basis but removing any infinite subset does not.
$r_A(n;a)$ counts the representations of $n$ that use $a$ as a summand, and the
solution set $S_A(n)$ is the set of $a\in A$ with $r_A(n;a)>0$ (pp. 1--2).

Theorem 1 (p. 2) is the paper's criterion: if $r_A(n)\to\infty$, if
$r_A(n;a)$ is bounded over all $n$ and $a$, and if $|S_A(m)\cap S_A(n)|$ is
bounded over all $m\ne n$, then $A$ contains a minimal and an
$\aleph_0$-minimal asymptotic basis of order $k$. The paper presents it as an
extension of an order-2 criterion of Erdős and Nathanson (Theorem 3 of their
1986 paper, its reference [2]) and notes that the second condition is automatic
for $k=2$ but a real restriction for $k\ge3$. Theorem 2 (p. 5) is the same
statement for strict bases. Theorem 3 (p. 10) applies both to the strict basis
$S$ of order $k$ built at random by Erdős and Tetali (Random Structures
Algorithms 1 (1990), the paper's reference [7]), whose strict count $r'_S(n)$
is of order $\log n$: $S$ contains a minimal and an $\aleph_0$-minimal
asymptotic basis of order $k$, of both kinds. The proof checks the hypotheses
through Lemmas 1 to 3 (pp. 10--15). The conclusions (p. 15) recall the
Erdős--Nathanson theorem that a basis of order 2 with $r'_A(n)>c\log n$ for
some $c>1/\log(4/3)$ contains a minimal one, say that an analogue for bases of
order $k>2$ is still to be found and needs new ideas, and ask whether
$r'_A(n)\to\infty$ suffices, a question they call open even for order 2,
adding that "it is possible that $r'_A(n)>c\log n$, for every $c>0$, is
sufficient" (p. 15).

Source:
<http://archive.dimacs.rutgers.edu/TechnicalReports/TechReports/1994/94-03.ps>,
reached from the report's abstract page
<https://archive.dimacs.rutgers.edu/archive/TechnicalReports/abstracts/1994/94-03.html>.
The report's title page prints no copyright or license notice, and the abstract
page, read on 2026-12-05, states no terms; the journal's full text at
<http://matwbn.icm.edu.pl/ksiazki/aa/aa69/aa6934.pdf> refused access on
2026-12-05, so its terms were not read. The term is unstated.

**Read status.** Claims checked: the definitions, Theorem 1 and the remark of
the conclusions were read clause by clause, and the proof of Theorem 1
(pp. 2--5) was followed; the statement of Theorem 3 was read, and its proof
(Lemmas 1 to 5) for its structure only. The report was read as text taken
from its PostScript file, in which the mathematical symbols are partly
garbled, not from page images. Nothing here is independently reviewed.

**Results.**

- [[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|Theorem 1]]
  (p. 2): a basis of order $k$ whose representation count tends to infinity,
  in which each element takes part in boundedly many representations of each
  integer and any two integers share boundedly many summands, contains a
  minimal and an $\aleph_0$-minimal asymptotic basis of order $k$.
- [[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_3|Theorem 3]]
  (p. 10): the Erdős--Tetali random basis of order $k$ contains minimal and
  $\aleph_0$-minimal asymptotic bases of order $k$, ordinary and strict.

**Bears on.** [[../wiki/problems/additive_bases/E0870/_index|#870]]:
Theorem 1 is a criterion in order $k\ge3$, for sums of exactly $k$ elements,
that yields a minimal subbasis without a logarithmic threshold but under two
independence conditions that a general basis need not meet; the conclusions
(p. 15) call the order-$k$ analogue of the Erdős--Nathanson threshold theorem,
the problem's question, open.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
