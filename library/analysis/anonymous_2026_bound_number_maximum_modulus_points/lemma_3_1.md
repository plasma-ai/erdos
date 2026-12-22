---
name: analysis/anonymous_2026_bound_number_maximum_modulus_points/lemma_3_1
title: "Lemma 3.1 on small coordinate products"
desc: |
  Each component of the logarithmic derivative correspondence contains points
  with nonzero product arbitrarily close to zero and finite common value
  different from the order at zero.
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:37:16Z
---

***

**Source.** Anonymous, [[analysis/anonymous_2026_bound_number_maximum_modulus_points/_index|Zenodo v6]],
(3.1)–(3.5) and Lemma 3.1, pp. 2–4.

**Statement.** For a nonzero nonmonomial entire $f$, let $m$ be
its order of vanishing at zero and $A(z)=zf'(z)/f(z)$. Write
$A=p/q$ with coprime entire numerator and denominator and put
$u^\#(w)=\overline{u(\bar w)}$, $B=A^\#$. Every irreducible
component of the curve

$$
p(z)q^\#(w)-q(z)p^\#(w)=0
$$

has points with $A(z)=B(w)\in\mathbb C\setminus\{m\}$ and
arbitrarily small positive $|zw|$.

**Proof.** Each component admits an implicit germ over the first
coordinate. The Iversen property of Lemma 2.1, stated by
[Eremenko](https://www.math.purdue.edu/~eremenko/dvi/gross2.pdf),
p. 1, gives continuation into a punctured chart at zero where
$A-m=\chi^k$. Here $k$ is the gap between the first two nonzero
Taylor exponents of $f$. Analytic continuation stays on the same
component. Over the reached component $U$ of $|B-m|<\delta$ for
a small regular level $\delta<1$, the local curve projects properly
with finite fibers. The component through the germ projects onto
$U$ by openness on its normalization and closedness of the image.

If $B$ takes the value $m$ in $U$, approach such a point off the
level set and lift in this chart. Otherwise $U$ is a direct tract
of $Q=\delta/(B-m)$. The maximum principle gives unboundedness
of $U$. Its complement is unbounded by the angular mean of $B-m$
when $f$ has a nonzero zero, and by unboundedness of the entire
function $B-m$ otherwise. By Lemma 2.2, using
[Bergweiler, Rippon and Stallard](https://arxiv.org/abs/0704.2712v2),
Theorem 2.1, the circular maximum $u_R$ of $\log|Q|$ extended
by zero satisfies $u_R/\log R\to\infty$. Lifting these maxima
gives $|zw|\ll R\exp(-u_R/k)\to0$.

**Bears on.** [[analysis/anonymous_2026_bound_number_maximum_modulus_points/proposition_4_2|Proposition 4.2]]
uses this on every component for the lower-limit question of
[[../wiki/problems/analysis/E1117/_index|Problem 1117]].

**Read status.** Proof verified at the stated external interfaces
in the [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|grade]].
The review checked Eremenko's statement of Stoïlow's property.
It did not inspect the 1936 original.
