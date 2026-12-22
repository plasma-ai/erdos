# Problem 1061 · Literature supplement

Frozen 2026-12-22T04:07:06Z. The two inputs are GI(4) and Möbius
orthogonality in the section “Explicit literature hypotheses and their limits” of
[the six-form argument](six_forms.md). The supplement identifies
the source papers and corrections. `verification.md` is
`docs/verification.md`. All page numbers below are printed pages unless
marked PDF. The statements below use the source numbering.

## References in the two papers citing the inputs

P.-Y. Bienvenu, [A higher-dimensional Siegel–Walfisz theorem](https://doi.org/10.4064/aa8600-10-2016),
Acta Arith. 179 (2017), pp. 79–100, cites [6, 7] on p. 83 and [6]
near (5.9) on p. 94. His references [7] and [6] on p. 100 correspond
respectively to [5] and [4] on p. 25 of E. Li,
[A resolution of Erdős problem 1061 on the sum-of-divisors function](https://arxiv.org/abs/2606.25849v1).

## Bienvenu [7] and Li [5] · GI(4)

`inverse.pdf` is B. Green, T. Tao and T. Ziegler,
[An inverse theorem for the Gowers $U^{s+1}[N]$-norm](https://doi.org/10.4007/annals.2012.176.2.11),
Ann. of Math. 176 (2012), 1231–1372. Use (1.1) and the interval
definition on p. 1232 (PDF 2), the nilmanifold definition and Conjecture
1.2 on p. 1233 (PDF 3), and Theorem 1.3 on p. 1235 (PDF 5). Theorem
1.3 asserts GI($s$) for every integer $s\ge3$. The following is the
$s=4$ case.

For a finite abelian group $H$, set $\Delta_h u(x)=u(x+h)\overline{u(x)}$
and
$$
\|u\|_{U^5(H)}^{32}=\mathbb E_{x,h_1,\ldots,h_5\in H}
   \Delta_{h_1}\cdots\Delta_{h_5}u(x).
$$
For $[N]=\{1,\dots,N\}$ take $H=\mathbb Z/\widetilde N\mathbb Z$
with $\widetilde N\ge 2^5 N$ and extend $f$ by zero to $\widetilde f$.
The paper defines
$$
\|f\|_{U^5[N]}=\|\widetilde f\|_{U^5(H)}/\|1_{[N]}\|_{U^5(H)}.
$$

For each $0<\delta\le1$ fix a finite family of nilmanifolds
$G/\Gamma$ with fixed smooth Riemannian metrics and two positive
constants $C(4,\delta)$ and $c(4,\delta)$ as provided by the theorem.
Here $G$ is a connected,
simply connected nilpotent Lie group of step at most four, and $\Gamma$
is discrete and cocompact. Given any integer $N\ge1$ and
$f:[N]\to\mathbb C$ with $|f|\le1$ and $\|f\|_{U^5[N]}\ge\delta$,
one can select a member of the family, $g\in G$, $x\in G/\Gamma$,
and $F:G/\Gamma\to\mathbb C$ with $|F|\le1$ and Lipschitz constant
at most $C(4,\delta)$ for its assigned metric such that
$$
\left|\mathbb E_{n\in[N]} f(n)\,\overline{F(g^n x)}\right|\ge c(4,\delta).
$$

`inverse-erratum.pdf` is the [authors' six-page erratum](https://terrytao.wordpress.com/wp-content/uploads/2024/04/erratum-4.pdf)
hosted by Tao, read 22 December 2026 UTC. Its PDF creation date is
23 April 2024. The overview is on p. 1. Section 2 on p. 2 addresses
filtrations, including $G_0=G_1$
for degree filtrations, Definition 4.1 (p. 1244) and Appendix C. Section 3
on pp. 3–5 gives Proposition 3.1 and the revised deduction of Proposition
7.3 (p. 1270). The original Proposition 8.3 is on p. 1274 and its
application on p. 1276.
Section 4 on pp. 5–6 concerns §§9–12 and Appendix E.

## Bienvenu [6] and Li [4] · Möbius orthogonality

`mobius.pdf` is B. Green and T. Tao,
[The Möbius function is strongly orthogonal to nilsequences](https://doi.org/10.4007/annals.2012.175.2.3),
Ann. of Math. 175 (2012), 541–566. Pages 541–542 (PDF 1–2)
describe the linear nilsequences. Theorem 1.1 spans pp. 542–543
(PDF 2–3), including footnotes 1–3. The first remark on p. 543
specializes to $g(n)=a^n h$ for $a,h\in G$.

Let $G/\Gamma$ have dimension $m\ge1$, with a filtration $G_\bullet$
of degree $d\ge1$ and a $Q$-rational Mal’cev basis $\mathcal X$
for $Q\ge2$, giving the metric $d_{\mathcal X}$. For
$g\in\operatorname{poly}(\mathbb Z,G_\bullet)$ and Lipschitz
$F:G/\Gamma\to[-1,1]$, the theorem states, for every $A>0$ and
integer $N\ge2$,
$$
\left|\frac{1}{N}\sum_{n=1}^N\mu(n)F(g(n)\Gamma)\right|
 \ll_{m,d,A} Q^{O_{m,d,A}(1)}
       (1+\|F\|_{\mathrm{Lip}})(\log N)^{-A}.
$$
The implicit constant is ineffective.

## Definitions and companion paper

`distribution.pdf` is [7] in `mobius.pdf`. It is B. Green and T. Tao,
[The quantitative behaviour of polynomial orbits on nilmanifolds](https://doi.org/10.4007/annals.2012.175.2.2),
Ann. of Math. 175 (2012), 465–540.

- Definition 1.1 and its remark on p. 466 (PDF 2) specify a connected,
  simply connected Lie group, a discrete cocompact lattice, and a
  descending filtration of closed connected subgroups with
  $G_0=G_1=G$, $G_{d+1}=\{1\}$ and $[G_i,G_j]\subseteq G_{i+j}$.
  The remark gives the lower central series.
- Definition 1.2(iii) on p. 467 (PDF 3) takes $\|F\|_{\mathrm{Lip}}$
  to be the supremum norm plus the Lipschitz constant. Definition 1.8 on
  p. 470 (PDF 6) requires all $i$-fold differences of $g$ to lie in
  $G_i$, using $\partial_h g(n)=g(n+h)g(n)^{-1}$.
- Definition 2.1 and its remarks on p. 478 (PDF 14) concern adapted
  Mal’cev bases and existence for the lower central series. Definitions
  2.2–2.4 on p. 479 (PDF 15) give the quotient metric, height and
  rationality. The structure constants must be rational of height at
  most $Q$. See also footnote 4, Lemma A.4 (p. 528, PDF 64),
  Proposition A.9 (p. 533, PDF 69) and Lemma A.15 (p. 536, PDF 72).
- Theorem 1.19 on p. 476 (PDF 12) is cited at the start of §2 of
  `mobius.pdf`.

`distribution-erratum.pdf` is B. Green and T. Tao,
[On the quantitative distribution of polynomial nilsequences – erratum](https://doi.org/10.4007/annals.2014.179.3.8),
Ann. of Math. 179 (2014), 1175–1183. It corrects `distribution.pdf`.
Pages 1175–1176 (PDF 1–2) identify the relevant results as Theorem 8.6
(p. 520) for several parameters, the one-variable Theorems 1.19 and
2.9, and the application in `inverse.pdf`, Theorem D.2 (p. 1343).
The equal-side statement is on pp. 1176–1177, its proof in §3 on
pp. 1179–1182 and the further corrections in §4 on pp. 1182–1183.
