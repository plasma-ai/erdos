---
name: additive_bases/nathanson_2010_cassels_bases
title: Cassels Bases
desc: |
  Presents the classical thin bases of finite order and gives a complete
  account of Cassels's construction of bases of order h whose nth element is
  asymptotic to a constant times n^h.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# Cassels Bases

[[additive_bases/_index|..]]

[[additive_bases/nathanson_2010_cassels_bases/theorem_1|theorem_1]]: Nathanson's lower bound for an asymptotic basis A of order h: its counting
function is at least a constant times x^(1/h) for large x, and its kth element
is at most a constant times k^h.

[[additive_bases/nathanson_2010_cassels_bases/theorem_8|theorem_8]]: Cassels's theorem, in Nathanson's presentation, that some basis C of order 2
has nth element equal to lambda n^2 + O(n) for a constant lambda > 0.

***

Melvyn B. Nathanson, Cassels bases. In *Additive Number Theory*, Springer,
New York, 2010, pp. 259--285, DOI 10.1007/978-0-387-68361-4_19 (Crossref
record, read 2026-12-05). The version read is arXiv:0905.3144v1 (19 May 2009,
21 pages); its arXiv record (https://arxiv.org/abs/0905.3144, read 2026-12-05)
gives the journal reference above and names arXiv's non-exclusive distribution
license, every other right reserved. The published chapter was not read.
Locators below are pages of arXiv v1.

Nathanson surveys constructions of thin bases. Section 2 (pp. 2--3) proves
that an asymptotic basis of order $h$ has $A(x)\gg x^{1/h}$ and $a_k\ll k^h$,
and calls a basis thin when $A(x)\ll x^{1/h}$. Section 3 (pp. 3--5) gives the
Raikov--Stöhr bases built from binary digits, and Section 4 (pp. 5--8) the
$g$-adic bases of Jia and Nathanson. Section 5 (pp. 8--10) calls a sequence
asymptotically polynomial of degree $d$ when $a_k\sim\lambda k^d$, and proves
Cassels's embedding theorem (Theorem 5, p. 8): for $0<\gamma<\alpha$, a
sequence with $\liminf(a_{k+1}-a_k)/a_k^{(h-1)/h}=\alpha>0$ is contained in a
sequence $C$ with $c_k=(\gamma k/h)^h+O(k^{h-1})$. Section 6 (pp. 10--14)
builds, after Cassels, a basis of order $2$ whose gaps grow linearly
(Theorem 7, p. 13) and deduces Cassels's theorem for $h=2$ (Theorem 8,
p. 14); Section 7 does the same for $h\ge3$ (Theorem 10, p. 19). Since a set
containing a basis is a basis, the added terms of the supersequence are
redundant, and the bases so built contain a proper sub-basis, so they are not
minimal; the paper does not say this, but it is the point Erdős and Graham
make about Cassels's construction. Open Problems
2--4 (pp. 19--20) ask for bases of order $h$ with $c_n=\gamma n^h+o(n^{h-1})$
or $+O(n^{h-2})$, and for the supremum of the $\lambda$ with $c_n\sim\lambda
n^h$ possible. The reference list prints the year of Cassels's paper as 1975
(p. 20); the paper appeared in 1957.

**Read status.** Claims checked for Theorems 1 and 8, read clause by clause on
the pages of arXiv v1; the proof of Theorem 1 and the deduction of Theorem 8
from Theorems 1, 5 and 7 were read through, and the proofs of Theorems 5 and 7
were not checked.

**Results.**

- [[additive_bases/nathanson_2010_cassels_bases/theorem_1|Theorem 1]] (p. 2):
  an asymptotic basis of order $h$ has $A(x)\gg x^{1/h}$ and $a_k\ll k^h$.
- [[additive_bases/nathanson_2010_cassels_bases/theorem_8|Theorem 8]]
  (Cassels; p. 14): some basis $C$ of order $2$ has $c_n=\lambda n^2+O(n)$
  with $\lambda>0$.

**Bears on.** [[../wiki/problems/additive_bases/E0326/_index|#326]]: Theorem 8
answers Erdős's first question, for an arbitrary basis of order $2$, yes; the
basis it gives is a supersequence of another basis and so is not minimal, and
the paper says nothing about minimal bases with $a_k/k^2$ convergent.
Theorem 1 shows that a basis of order $2$ has $a_k\ll k^2$, so a limit of
$a_k/k^2$, when it exists, is finite.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
