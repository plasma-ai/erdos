---
name: problems/additive_bases/E0336
title: Problem 336
desc: |
  Asks for $\lim_r h(r)/r^2$, where $h(r)$ is the largest finite exact order
  of an additive basis of order at most $r$.
tags:
- Number theory
- Additive bases
status: claimed
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:45:11Z
---

# Problem 336

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0336/claims/_index|claims/]]: The 2 claim pages of Problem 336, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** For $r\geq 2$ let $h(r)$ be the maximal finite $k$ such that
there exists a basis $A\subseteq \mathbb{N}$ of order $r$ (so every large
integer is the sum of at most $r$ integers from $A$) and exact order $k$ (so
every large integer is the sum of exactly $k$ integers from $A$).

Find the value of

$$
\lim_r \frac{h(r)}{r^2}.
$$

**Formulation.** Repetitions are allowed. Both claims read the
erdosproblems.com phrase “at most $r$” as an upper bound on the
number of terms. They take exact order to be the least positive fixed
length that works for every sufficiently large integer. Counting every
successful length would give no finite maximum even for the basis of
all positive integers.

The Statement does not explicitly require either $r$ or $k$ to be
least. Erdős and Graham [ErGr80b, p. 201] require both minima. Their
concluding remark 1 asks for the limit of $g(r)/r^2$, where $g(r)$
is the largest finite exact order among bases whose least variable
order equals $r$. Their construction in (19) gives an upper bound
of $r$ on the variable order.

**Status.** Claimed. With $r$ as an upper bound, the maximum $h(r)$
exists for every $r\ge2$ and the limit is $1/3$.
[[problems/additive_bases/E0336/claims/2026_07_15_snyder|Colin Snyder]]
claimed this result on 15 July 2026. The
[[problems/additive_bases/E0336/claims/evidence/verify/whole_claim/_index|review and grade]]
cover [[problems/additive_bases/E0336/claims/2026_12_22_plasma_ai|Plasma AI's separate written proof]].
Since $g(r)\le h(r)$, the upper bound gives
$\limsup_r g(r)/r^2\le1/3$. The proof leaves the matching lower
bound for $g(r)$ unresolved.
The erdosproblems.com label through 6 October 2026 was OPEN.

**Source.** [erdosproblems.com/336](https://www.erdosproblems.com/336), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #336,
https://www.erdosproblems.com/336.

**References.**

- [ErGr80b] Erdős, P. and Graham, R. L., On bases with an exact order. Acta
  Arith. (1980), 201-207.
- [Gr88] Grekos, Georges, Sur l'ordre d'une base additive. ([1988?]), Exp. No.
  31, 13.
- [Na93] Nash, John C. M., Some applications of a theorem of M. Kneser. J.
  Number Theory (1993), 1-8.
- [Pl04] Plagne, Alain, \`A propos de la fonction $X$ d'Erdős et Graham. Ann.
  Inst. Fourier (Grenoble) 54 (6) (2004), 1717-1767.

**Formalization.** Snyder reports a Lean 4 proof of
`Erdos336.problem336`. The development has not been built or audited
here. The review covers the written proof.

## Current assessment

Plasma AI's [proof](claims/evidence/assets/whole_claim/derivation.md)
transfers the representation problem to a compact group. For large
$r$, if the sumset of $4\lfloor r^2/20\rfloor$ copies of the translated
generators still misses a point, a Fourier coefficient puts the
generators in a short arc. After accounting for the period of the
lift, a triangle covering bound controls the reciprocal of the arc
width and yields the coefficient $1/3$. Returning to the integers
costs only $3r$ additional summands. This gives the uniform upper
bound $(r+2)^2/3+O(r)$ on the least fixed length whenever it exists.

For $r\ge3$ and $u=\lfloor r/3\rfloor$,
[[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/lemma_26|Plagne's periodic example]]
at $3u$ has variable order at most $3u$ and exact order $3u^2+4u$.
The proof verifies this example directly. The two bounds give the
same limit for $h(r)/r^2$ along all integers. When $r=3u+1$ or
$3u+2$, the example already works with fewer than $r$ terms, so it
cannot give a lower bound for $g(r)$ at those orders.

The erdosproblems.com commentary gives the example
$A=\bigcup_{k\ge0}(2^{2k},2^{2k+1}]$ of order $2$ and exact order
$3$. Erdős and Graham [ErGr80b] proved that a basis has an exact
order exactly when the consecutive differences $a_2-a_1,a_3-a_2,\ldots$ of its
elements are coprime (their Theorem 1), bracketed their $g(r)$ between
$\frac14(1+o(1))r^2$ and $\frac54(1+o(1))r^2$ (their (7)) and stated $g(2)=4$
without proof (their concluding remark 1). The site credits Grekos [Gr88]
with $\liminf_r h(r)/r^2\ge1/3$ and Nash [Na93] with
$\limsup_r h(r)/r^2\le1/2$ and $h(3)=7$. Plagne [Pl04] proved
$\lfloor h(h+4)/3\rfloor\le X(h)\le h(h+1)/2+\lceil(h-1)/3\rceil$
([[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/theorem_1|Théorème 1]]),
from which the site takes $10\le h(4)\le11$.
[[problems/additive_bases/E0336/claims/2026_07_15_snyder|Snyder's page]]
discusses the proposed identification of the removal function $X(r)$
with $h(r)$. The written proof works with $h(r)$ directly.

**Search scope.** The historical account draws on erdosproblems.com
and the Erdős and Graham and Plagne source cards. Grekos and Nash are
cited from the site. The
[[problems/additive_bases/E0336/claims/2026_12_22_plasma_ai|written claim page]]
records the search for prior results and its limits.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_1980_bases_exact_order/_index|erdos_1980_bases_exact_order]]
- [[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/_index|plagne_2004_propos_de_la_fonction_d_erdos]]
- [[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/conjecture_2|plagne_2004_propos_de_la_fonction_d_erdos / conjecture_2]]
- [[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/inequality_1_7|plagne_2004_propos_de_la_fonction_d_erdos / inequality_1_7]]
- [[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/lemma_26|plagne_2004_propos_de_la_fonction_d_erdos / lemma_26]]
- [[../library/additive_bases/plagne_2004_propos_de_la_fonction_d_erdos/theorem_1|plagne_2004_propos_de_la_fonction_d_erdos / theorem_1]]

<!-- END problem library links -->
