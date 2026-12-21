---
name: integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2
title: "Proposition 2.2: no four sets of measure at least 1/5 with three vanishing progression integrals on a connected compact group"
desc: |
  States that in a compact metrizable connected abelian group there are no
  subsets A, B, C, D of a set S, each of measure at least 1/5, such that
  almost no three-term progression has its terms, in order, in A, S, B, or in
  S, A, C, or in S, B, D. An example in the paper's Section 8 shows that this
  fails when 1/5 is replaced by 1/6 or any smaller number.
created: 2026-12-17T01:33:20Z
updated: 2026-12-17T07:11:17Z
---

***

## Statement

**Notation** (p. 4). $H$ is a compact metrizable connected abelian group,
written additively, with its Haar probability measure, and $|E|$ is the
measure of a measurable set $E\subseteq H$. Sets that differ by a null set are
identified. For bounded measurable functions $U,V,W$ on $H$,

$$[U,V,W]=\int_{H^2}U(x-y)\,V(x)\,W(x+y)\,dx\,dy,$$

and a set written in a bracket stands for its indicator function. So $[X,Y,Z]$
is the probability that the progression $x-y,\,x,\,x+y$, with $x$ and $y$
independent and uniform on $H$, has its three terms in $X$, $Y$ and $Z$ in
this order.

**Proposition 2.2** (p. 6). There are no measurable sets
$A,B,C,D\subseteq S\subseteq H$ with

$$|A|,|B|,|C|,|D|\ge\tfrac15\qquad\text{and}\qquad
[A,S,B]=[S,A,C]=[S,B,D]=0\qquad\text{(display (2.4))}.$$

**The threshold** (Section 8, pp. 22--23). The statement fails when $1/5$ is
replaced by $1/6$ or any smaller number. For an integer $k\ge6$ take
$H=\mathbb R/\mathbb Z$, let $A$ and $B$ be the closed arcs of length $1/k$
centered at $1/6$ and $-1/6$, and put $C=B$, $D=A$ and $S=A\cup B$: the four
sets have measure $1/k$ and the three brackets vanish. The paper says that its
arguments do not decide which thresholds strictly between $1/6$ and $1/5$
suffice. It also says that the example "concerns the three geometric
constraints alone" (p. 23): it is not a multiplicative function without
triples of ones.

**Source.** Y. Lavi, *Three consecutive fifth-power residues and the density
of multiplicative triples*, Zenodo DOI 10.5281/zenodo.25309371, version 1
(dated 17 December 2026), 25 pp.; Proposition 2.2, p. 6, with the definitions
on pp. 4--5; proof, Section 2, pp. 5--10; the example, Section 8, pp. 22--23.
A preprint, not peer reviewed (see the
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/_index|card]],
which names the edition read and the paper's statement of AI use).

**Read status.** Claims checked: the statement, the definitions it uses and
the example of Section 8 were read clause by clause on the print. The proof
was also read step by step, by Claude Opus 5.5 and separately by Claude Fable
5.2, and no error was found; that is the corpus's own reading, not a filed
check or an outside review (the card gives its limits), so the proposition is
recorded as stated, not as verified here. The statements of the two theorems
of Tao that it uses were compared with their arXiv text, and the paper applies
them within their hypotheses; their proofs were not read.

## Proof pointer

Pages 5--10, by contradiction. Write $X\oplus Z$ for the open set where the
convolution $\mathbf 1_X*\mathbf 1_Z$ is positive. For a closed subgroup
$L\le H$ let $P_L$ be the average over the cosets of $L$, let
$X_L=\{P_L\mathbf 1_X>0\}$, and let $L^{[2]}=\{h\in H:2h\in L\}$. Because $H$
is connected, $x\mapsto2x$ is onto and preserves the measure, and
$[X,Y,Z]=\int_Y(\mathbf 1_X*\mathbf 1_Z)(2x)\,dx$ (display (2.1), p. 5).

*Sumsets* (Lemma 2.1, pp. 5--6). For $X,Z$ of positive measure,
$|X\oplus Z|\ge\min(1,|X|+|Z|)$. If equality holds and $|X|+|Z|<1$, then $X$
and $Z$ are, up to null sets, the preimages of two arcs of the circle under
one nonzero continuous character of $H$. The inequality comes from Theorem 1.1
of Tao's paper, and the equality case from its Theorem 1.5, the paper's
Theorem A (p. 5), by letting the error in that theorem tend to zero.

*Disjointness* (p. 7). A zero bracket also vanishes for the single difference
$y=0$, so $A\cap B$, $A\cap C$ and $B\cap D$ are null. Hence
$m=|S|\ge2/5$. If $m=2/5$, then $S$ is the disjoint union of $A$ and $B$, with
$C=B$, $D=A$ and $|A|=|B|=1/5$.

*Projection* (Lemma 2.3, pp. 6--7). Let $[X,Y,Z]=0$ and $M=L^{[2]}$. For
$0<t<1$ the level sets $E=\{P_L\mathbf 1_X>t\}$ and
$G=\{P_L\mathbf 1_Z>1-t\}$ have $|Y_M|+|E\oplus G|\le1$. If also $|Y|>0$ and
both $|X_L|$ and $|Z_L|$ are less than $\tau=|X|+|Z|$, then $\tau<1$ and
$|Y_M|\le1-\tau$.

*Propagation* (pp. 7--8). Bounds on the projections to the cosets of $L$ pass
to those of $M=L^{[2]}$. Lemma 2.4 treats $m>2/5$: if $|S_L|<m+1/5$ and
$|A_L|,|B_L|<2/5$, then $|S_M|\le3/5$ and the same bounds hold for $M$. Each
bound is one use of Lemma 2.3, and the slack is $3/5<m+1/5$. Lemma 2.5 treats
$m=2/5$, where that slack is gone: if $|S_L|\le3/5$ and $|A_L|,|B_L|<2/5$, the
same bounds hold for $M$. If $|A_M|\ge2/5$, the level sets would force
equality in Lemma 2.1, so $R=\{P_L\mathbf 1_S=1\}$ and $B_L$ would be
preimages of arcs $I$ and $J$, with $I\setminus J$ in $A$ and $I\cap J$ in
$B$. Short progressions across an endpoint of $J$ inside $I$ would then give
$[A,S,B]>0$. The case of $B_M$ is symmetric.

*Start* (Section 2.4, pp. 8--9, with Lemma 2.6, p. 9). Let
$\Gamma_1\subseteq\Gamma_2\subseteq\cdots$ be finitely generated groups of
characters that exhaust the dual group of $H$, let $L_j$ be the subgroup on
which all characters in $\Gamma_j$ vanish, and $M_j=L_j^{[2]}$. For all large
$j$ the bounds of Lemma 2.4 or Lemma 2.5 hold for $M_j$. For $m=2/5$ this
needs the strict inequalities $|A\oplus B|>2/5$, $|S\oplus A|>3/5$ and
$|S\oplus B|>3/5$; equality in any of them would give arcs by Lemma 2.1, and
the zero brackets exclude every such pair of arcs.

*End* (p. 10). Start from $M_j$ and take preimages under doubling again and
again. From the second subgroup on, the set where the average of
$\mathbf 1_S$ is positive has measure at most $3/5$. The group $\Gamma_j$ is
free of finite rank, so $\bigcap_k2^k\Gamma_j=\{0\}$ and these averages
converge in $L^2(H)$ to the constant $m>0$. Then the measures of those sets
tend to $1$, a contradiction.

## Dependencies

Lemmas 2.1 and 2.3 to 2.6 of the paper, which have no pages here. Outside
theorems: T. Tao, *An inverse theorem for an inequality of Kneser*,
arXiv:1711.04337, Theorem 1.1 (display (2.2), p. 5) and Theorem 1.5
(Theorem A, p. 5). That paper is not held in this library.

## Bears on

- [[../wiki/problems/integer_sequences/E0436/_index|Problem 436]]: the
  proposition does not mention power residues. It supplies the contradiction
  in the case of infinite distance of the proof of
  [[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|Theorem 1.1]],
  which gives the case $k=5$ of the second question. There the four sets have
  measure at least $1/\ell$ for functions into $\mu_\ell$, so the threshold
  $1/5$ covers $\ell=3$ and $\ell=5$. For odd $k\ge7$ the corresponding
  measure is $1/k<1/6$, where the arcs above satisfy all the constraints, so
  an argument of this kind for those $k$ would need more than the three zero
  brackets. The example decides nothing about $\Lambda(k,3)$.
