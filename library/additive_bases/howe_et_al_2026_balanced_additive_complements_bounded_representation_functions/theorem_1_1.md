---
name: additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1
title: Theorem 1.1 of Howe, Huffman, Kohlmeyer and Kruer
desc: |
  Two positive sequences with $|a_i-b_i|\le5\sqrt{b_i}$ represent
  each integer from 16384 onward between one and 47005 times.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T04:48:32Z
---

***

## Statement

There are infinite sets $A=\{a_1<a_2<\cdots\}$ and
$B=\{b_1<b_2<\cdots\}$ of positive integers such that

$$
\begin{aligned}
|a_i-b_i|&\le5\sqrt{b_i} &&(i\ge1),\\
n&\in A+B &&(n\in\mathbb Z,\ n\ge16384),\\
r(n)&\le47005 &&(n\in\mathbb Z),
\end{aligned}
$$

where $r(n)$ counts ordered pairs $(a,b)\in A\times B$ with $a+b=n$.

**Source.**
[[additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/_index|Howe, Huffman, Kohlmeyer and Kruer]],
[November 2026 manuscript](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.pdf),
p. 1, Theorem 1.1, (1.2)–(1.4). The [source](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.tex)
gives the count and question at lines 73–87, the theorem at lines
91–100 and its proof at lines 110–546.

**Read depth.** Proof verified for the three bounds together and
the negative answer in the November source. The
[[../wiki/problems/additive_bases/E1145/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/additive_bases/E1145/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC cover §§2–6, pp. 2–6. They exclude
Corollary 7.1, which permits zero and asks for coverage of all
nonnegative integers. The Hexagon 2611.00758v1 statement on
p. 1 and the Lean conclusions were checked on 20 December 2026.
The written review makes no finding about a Lean replay.

## Proof sketch

At stage $k\ge3$ take $q=3^k$ and let $p$ be the least power of two
greater than $q$. Then $q<p<2q$ and the next scales are $3q,dp$
with $d\in\{2,4\}$. Take $p^2\le U<p^2+p$ and $p^2\le V<p^2+q$.
The candidates, with all parameters integral, are

$$
\begin{aligned}
U+pX+sq &\quad(0\le X<261q,\ 0\le s<3),\\
V+qY+up &\quad(0\le Y<261p,\ 0\le u<2).
\end{aligned}
$$

**Selection.** Lemma 3.1 separates each block from the earlier
ones on the same side. Avoiding their shifted residue classes
excludes at most $9/16$ of the choices for $U$ and $2/9$ for $V$.
The entire earlier union on side $A$ has at most $1567$ points
per class modulo $q$, and on side $B$ at most $1567$ per class
modulo $p$. Upon passing to the next moduli, at most one subclass
per old class has more than $784$ earlier points. Avoid it.
Each class receives at most $3\cdot261=783$ candidates on side
$A$ and at most $2\cdot261=522$ on side $B$, preserving the bound.

For each $0\le t\le260$ group the points by $X=x+qt$, $Y=y+pt$ and
$x=\lfloor qy/p\rfloor$, where $0\le x<q$, $0\le y<p$.
Each $x$ has one or two possible $y$ values. At least two $A$
candidates and at least one $B$ candidate for each $y$ survive
the exclusion. Thus each group can keep equal numbers on both
sides while retaining every surviving unshifted point. Proposition
3.2 gives matching distance at most $5p$.

**Coverage.** For each integer $16p^2\le n\le256p^2$, reducing
modulo $q$ and $p$ gives $x,y$ in the same ranges with
$n=U+V+px+qy+pqR$, $12\le R\le507$. There are at least thirteen
consecutive choices of $t$ with $0\le t,R-t\le260$. At most five
of any thirteen are excluded on side $A$ modulo $3$ and at most
seven on side $B$ modulo $d$. For a remaining choice the two
unshifted points with $X=x+qt$ and $Y=y+p(R-t)$ were both kept.
They need not have been matched to each other. Proposition 4.2
thus covers the whole interval. Successive intervals overlap or
meet, starting at $16\cdot32^2=16384$.

**Counting and ranks.** Every block is nonempty by coverage,
so both sets are infinite. Each element lies between $p^2$ and
$263p^2$ at its scale. The larger block index of any pair summing
to $n$ therefore has $p^2\le n\le526p^2$. At most five indices
qualify since $4^5>526$. At each, the two mixed cases restrict
earlier partners to three or two classes respectively. Within
a block each shift pair allows at most $261$ choices of $X$
by reduction modulo $q$. Proposition 5.2 gives

$$
r(n)\le5(3\cdot1567+2\cdot1567+6\cdot261)=47005.
$$

Each matched distance is at most five times the square root of
either point. Applying this to images and inverse images of the
first $i$ terms gives both $b_i\le a_i+5\sqrt{a_i}$ and
$a_i\le b_i+5\sqrt{b_i}$, proving the rank bound (Lemma 6.1).

**Bears on.** [[../wiki/problems/additive_bases/E1145/_index|Problem 1145]].
Since $b_i\ge i$, the rank bound gives $|a_i/b_i-1|\le5/\sqrt i$.
The limsup of the ordered count is finite.

**Formalization.** In `Erdos1145.lean`, lines 1925–1996,
`convolution_eq_card` identifies the count and `full_counterexample`
states positivity, convergence of the ratio, coverage from $16384$
and the bound on the convolution.
