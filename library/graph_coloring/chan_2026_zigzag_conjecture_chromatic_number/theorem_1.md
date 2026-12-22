---
name: graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1
title: Theorem 1 (B) on the lower bound for concentration width
desc: |
  For fixed $\varepsilon>0$, every interval of length $n^{\lambda(n)-\varepsilon}$
  has vanishing probability for the chromatic number of $G(n,1/2)$,
  uniformly over the location of the interval.
created: 2026-12-22T08:53:34Z
updated: 2026-12-22T08:53:34Z
---

***

**Source.**
[[graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/_index|Chan]],
[Hexagon 2612.04864v1](https://hexagonmath.org/pdf/2612.04864v1#page=1),
Theorem 1 (B), p. 1.

**Statement.** Let $G_n$ be the simple graph on $[n]$ with each edge
present independently with probability $1/2$. Write $\chi_n$ for the
minimum number of colors in a proper vertex coloring. For large $n$ set

$$
\begin{gathered}
\alpha_0=2\log_2 n-2\log_2\log_2 n+2\log_2(e/2)+1,\qquad
a=\lfloor\alpha_0\rfloor,\\
\mu_j=\binom nj 2^{-\binom j2},\qquad
\theta=\log_n\mu_a,\qquad
\lambda(n)=\tfrac12\max\{\theta,1-\theta\}.
\end{gathered}
$$

Thus $\mu_a$ is the expected number of independent sets of size $a$.
For every fixed $\varepsilon>0$,

$$
\lim_{n\to\infty}\sup_{x\in\mathbb R}
\mathbb P\bigl(\chi_n\in[x,x+n^{\lambda(n)-\varepsilon}]\bigr)=0.
$$

**Proof pointer.** Section 4, p. 6, and Part IV §§4–5, pp. 23–24, pass
to subsequences on which the fractional part of $\alpha_0$ has a limit
$\delta$. For $0<\delta\le1/3$, the argument uses III (5) and VIII (1)
to compare the chromatic number with the point where the logarithm
of a weighted matching sum crosses zero. At $1/3$ it uses two sizes of
color classes. For $1/3<\delta<1$, it uses normal limits from XI (15)
up to and including $1/2$ and X (4) above $1/2$. The endpoints $0$ and
$1$ use the planting argument of VIII §6 and XII. The final subsequence
argument keeps the exponent $\lambda(n)$ at each order.

**Dependencies.** The method draws on the coloring profiles of
[Heckel and Panagiotou](https://arxiv.org/abs/2306.07253v3), §§4, 6–7,
and the weighted matching sum of
[[graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/_index|Howe, Huffman, Kohlmeyer and Kruer]]
(see p. 5 of Chan's paper). Part II gives a covariance identity from
[Chatterjee](https://arxiv.org/pdf/math/0611213v4#page=4), Lemma 2.3.
The paper gives its own comparisons in Parts V–XI.

**Correction on p. 37.** In Part VI §4 let $x$ be the number of vertices
before extracting identical classes, $y$ the number left, $\tau=y/x$
and $L=\log n$. For $0<y<n^{.01}$ the comparison $|\log\tau|>.99L$
can fail. The
[[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/zigzag/grade|grade]]
gives an example with $x/n\to .96$ and $y/n^{.01}\to .98$.
Since $x\asymp n$, the valid comparison is
$|\log\tau|\ge .99L-O(1)$. Thus $\sqrt L=o(|\log\tau|)$ in this range.

For $0<\tau\le .01$, the log of the extraction weight $U(\ell)$ per
remaining vertex is bounded above by
$\tfrac12\log(1.6\tau)+.007+o(1+|\log\tau|)$. For $y<n^{.01}$ its
negative term absorbs the extra $O(y\sqrt L)$ in the total log cost
from VI (5). For $y\ge n^{.01}$ that extra cost is absent and the
largest main term is $\tfrac12\log(.016)+.007<-2.06$. The factor
$2^r$ for $r$ remaining classes costs $O(y/L)$ in the logarithm.
Thus the product of $U(\ell)$, $2^r$ and the factor in VI (5) is at
most $\exp\{O(L^5)-2y\}$ as in VI (8). The empty residue gives the
same bound for $y=0$.

**Read status.** Proof verified. The
[[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/zigzag/_index|independently graded review]]
of 22 December 2026 covers the written proof of (B) in this edition
with the qualification above. It includes the normal limits used
for (B). It excludes (A) as a separate conclusion, unused alternatives
and any formal proof. External results were checked at statement depth.

## Bears on

- [[../wiki/problems/graph_coloring/E1156/_index|Problem 1156]].
  Since $\lambda(n)\ge1/4$, the bound implies vanishing
  probability for every fixed number of points and for intervals of
  radius $n^d$ with fixed $0<d<1/4$. The
  [[../wiki/problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan|claim page]]
  gives both deductions.
