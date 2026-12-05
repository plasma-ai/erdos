---
name: set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1
title: "Theorem 1 (p. 276): f(r,p,2) ≤ (3√3/4)r/(√p − o(√p)) ≤ 1.3r/(√p − o(√p)) when p < 0.01r^{2/3}"
desc: |
  Kostochka's main theorem: when p < 0.01r^{2/3}, an r-uniform family in
  which every p members have a two-point transversal has transversal number at
  most (3√3/4)r/(√p − o(√p)); the o-term is asymptotic in p and not made
  explicit, so the bound gives no number for a fixed p.
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T06:53:35Z
---

***

**Source.** Theorem 1, p. 276, of Alexandr V. Kostochka, *Transversals in
uniform hypergraphs with property $(p,2)$*, Combinatorica 22 (2002), 275--285,
DOI 10.1007/s004930200013, proved through Theorem 2 (p. 277) and §§ 3--4
(pp. 277--285); the edition read is named on the
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/_index|source card]].

## Statement

Notation (p. 275): a family has property $(p,2)$ if every subfamily of
exactly $p$ members has a transversal of at most two points, and $f(r,p,2)$ is
the largest transversal number of an $r$-uniform family with property
$(p,2)$.

**Theorem 1** (p. 276, quoted). "If $p<0.01r^{2/3}$, then
$f(r,p,2)\leq\frac{3\sqrt3}{4}\,\frac{r}{\sqrt p-o(\sqrt p)}\leq1.3\frac{r}{\sqrt p-o(\sqrt p)}$."

The abstract (p. 275) states it as $f(r,p,2)\le1.3\frac{r}{p^{0.5}-o(p^{0.5})}$
"for large $p$ and huge $r$". The paper compares it (p. 276) with Theorem A of
[1], which gives $\frac{r}{\sqrt p}<f(r,p,2)\le\frac{2r}{\sqrt p-o(\sqrt p)}$:
Theorem 1 lowers the factor 2 to $3\sqrt3/4\approx1.299$.

**What "huge" and "large" mean.** "Huge $r$" is the hypothesis
$p<0.01r^{2/3}$, that is $r>1000\,p^{3/2}$; for example $r>27{,}000$ at
$p=9$. "Large $p$" is not quantified. The $o(\sqrt p)$ is a function of $p$
that the paper does not specify, small compared with $\sqrt p$ as $p$ tends
to infinity. It comes from the $o(r^2/f^2)$ of Theorem 2, taken as $r/f$
tends to infinity, and from Lemma 2, which assumes $x=r/f$ "sufficiently
large" (p. 277) so that the Iwaniec--Pintz Lemma 1 applies above a threshold
$n_0$ that the paper does not give; Theorem 2 is proved only for $f/6$ and
$r/(48f)$ integers, "since we are interested only in large $f$ and $r/f$"
(p. 277). So the theorem is asymptotic in $p$ and gives no explicit bound at
any fixed $p$. The main term alone is not a valid bound for small $p$: at
$p=6$ it would be about $0.53r$, while $f(r,6,2)=r$ (cited p. 276); at $p=7$
about $0.49r$, while $f(4k,7,2)\ge3k+1$ for $k\ge10$ (cited p. 276).

**From Theorem 2** (a step the paper does not write; derived here). Let
$\mathcal B$ be $r$-uniform with property $(p,2)$ and $p<0.01r^{2/3}$. If
$\mathcal B$ has fewer than $p$ members, then $\tau(\mathcal B)\le p-1$, far
below the bound. Otherwise take $f$ with $10r^{2/3}<f<r$ and
$\frac{27}{16}\frac{r^2}{f^2}+o\left(\frac{r^2}{f^2}\right)<p+1$. If
$\tau(\mathcal B)>f$, Theorem 2 gives a subfamily of at most $p$ members with
no two-point transversal; extended to exactly $p$ members, it contradicts
property $(p,2)$. Hence $\tau(\mathcal B)\le f$ for every such $f$, which is
$f\approx\frac{\sqrt{27}}{4}\,\frac{r}{\sqrt p}$ up to the $o$-term, and
$\sqrt{27}/4=3\sqrt3/4$. The constraint $10r^{2/3}<f$ at this $f$ is
$p<0.0169\,r^{2/3}$ up to the $o$-term, which the hypothesis
$p<0.01r^{2/3}$ meets.

## Proof pointer

Pages 277--285, through
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_2|Theorem 2]]:
a family of $r$-sets with transversal number above $f$ contains at most
$\frac{27}{16}(r/f)^2(1+o(1))$ members with no two-point transversal. The
step to Theorem 1 is the contrapositive with $p$ in place of that count, as
above.

## Read depth

Claims checked: the statement, the abstract's form and the comparison with
Theorem A were read clause by clause on the page images of pp. 275--276; the
derivation from Theorem 2 and the constants $3\sqrt3/4\le1.3$ and $0.0169$
were checked here. The proof of Theorem 2 was read in full and not checked
step by step (see its page). Nothing here is independently reviewed.

## Dependencies

[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_2|Theorem 2]],
Lemma 2 (p. 277) and Lemma 1, the theorem of Iwaniec and Pintz (Monatsh.
Math. 98 (1984)), which the library does not hold.

## Bears on

- [[../wiki/problems/set_systems/E0644/_index|Problem 644]]: in the
  problem's letters (set size $k$, $r$ sets tested together, the problem's
  $f(k,r)$ being the paper's $f(k,r,2)$), the theorem gives
  $f(k,r)\le\frac{3\sqrt3}{4}\,\frac{k}{\sqrt r-o(\sqrt r)}$ whenever
  $r<0.01k^{2/3}$, the $o$-term asymptotic in $r$. For each fixed $r$ this
  covers all large $k$, so $\limsup_k f(k,r)/k$ is at most
  $\frac{3\sqrt3}{4}/(\sqrt r-o(\sqrt r))$; with Theorem A(i),
  $f(k,r)>k/\sqrt r$, the ratio $f(k,r)/k$ is of order $1/\sqrt r$ for large
  $r$. The theorem gives no explicit bound for any fixed $r$, including
  $r=7$, and does not show that $f(k,r)/k$ converges, so it settles neither
  question.
