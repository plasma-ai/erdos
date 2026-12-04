---
name: ramsey_theory/lazebnik_mubayi_2002_new_lower_bounds_ramsey_numbers_graphs_hypergraphs
desc: |
  Colors complete graphs and hypergraphs over finite fields to prove
  tk^2+1 <= r_k(K_{2,t+1}) <= tk^2+k+2 for t and k powers of one prime and
  r_k(C_4) >= k^2+2 for every prime power k, with hypergraph analogues.
license: unstated
created: 2026-12-04T01:56:32Z
updated: 2026-12-04T01:56:32Z
---

# ramsey_theory/lazebnik_mubayi_2002_new_lower_bounds_ramsey_numbers_graphs_hypergraphs

[[ramsey_theory/_index|..]]

[[ramsey_theory/lazebnik_mubayi_2002_new_lower_bounds_ramsey_numbers_graphs_hypergraphs/theorem_1|theorem_1]]: Lazebnik and Mubayi's bracket t k^2 + 1 ≤ r_k(K_{2,t+1}) ≤ t k^2 + k + 2,
the lower bound for t and k powers of one prime, with the four-cycle bound
r_k(C_4) ≥ k^2 + 2 for every prime power k, odd or even.

***

F. Lazebnik and D. Mubayi, *New lower bounds for Ramsey numbers of graphs and
hypergraphs*, Advances in Applied Mathematics 28 (2002). The journal version
was not read.

## Source versions

The copy read for this card is the authors' manuscript, fifteen pages with a
text layer, from <https://homepages.math.uic.edu/~mubayi/papers/hypramsub.pdf>.
Its first page prints the date June 11, 2005, which is also the creation date
in the file's metadata, and no journal header; the journal version was not
compared with it. Labels and pages on this card and its result page are the
manuscript's.

Read status: claims checked. Theorem 1 (p. 2) and Theorem 4 (p. 3) were read
clause by clause on the page images and in the text layer; the proof of
Theorem 4 (pp. 3--5) and the proof of the upper bounds (Section 3, pp. 5--6)
were read but not checked step by step. The rest of the paper was read in the
text layer for the account below.

## Contents

Here $r_k(G)$ is the least $n$ such that every $k$-coloring of the edges of
the complete $r$-graph $K_n^{(r)}$ has a monochromatic copy of the $r$-graph
$G$ (pp. 1--2), the convention of the problem pages, and
$\mathcal H^{(r)}(s,t)$, for integers $r,s,t\ge2$, is the complete $r$-partite
$r$-graph with $r-2$ parts of size $1$, one of size $s$ and one of size $t$
(p. 2), so that $\mathcal H^{(2)}(s,t)=K_{s,t}$.

- [[ramsey_theory/lazebnik_mubayi_2002_new_lower_bounds_ramsey_numbers_graphs_hypergraphs/theorem_1|Theorem 1]]
  (p. 2): for a prime $p$, $tk^2+1\le r_k(K_{2,t+1})\le tk^2+k+2$, the lower
  bound when $t$ and $k$ are both powers of $p$; and $r_k(C_4)\ge k^2+2$ for
  every prime power $k$. Page 2 presents it as a slight improvement of the
  lower bound $tk^2-O(k^{3/2})$ of Axenovich, Füredi and Mubayi (display (1)),
  as the extension of Lazebnik and Woldar's $r_k(C_4)\ge k^2+2$ from odd prime
  powers to all prime powers, and as the exact form of the upper bound
  $(t+o(1))k^2$ that the Kővári--Sós--Turán theorem gives (display (2)).
- Theorem 2 (p. 2): for a prime $p$,
  $tk^2-k+1\le r_k(\mathcal H^{(r)}(2,t+1))\le tk^2+k+r$, the lower bound
  when $t$ and $k$ are both powers of $p$.
- Theorem 3 (p. 3, proved in Section 4, pp. 6--8): for fixed $t,s>1$ with
  $t>(s-1)!$, $(1-o(1))k^s\le r_k(\mathcal H^{(r)}(s,t))\le O(k^s)$, and
  $r_k(\mathcal H^{(r)}(3,3))=(1+o(1))k^3$, from colorings by norm
  hypergraphs after Kollár, Rónyai and Szabó and Alon, Rónyai and Szabó.
- Theorem 4 (p. 3), which proves the lower bounds of Theorems 1 and 2: for
  positive integers $k$, $r$, $t$ with $k$ and $t$ powers of a prime $p$,
  $r_k(\mathcal H^{(r)}(2,t+1))$ is at least $tk^2-k+1$ when $r\ge3$,
  $tk^2+1$ when $r=2$, and $k^2+2$ when $r=2$ and $t=1$. The proof
  (pp. 3--5) colors $K_n^{(r)}$ with $k$ colors over the field of $q=tk$
  elements, the colors being the cosets of an additive subgroup of order
  $t$, and for $r=2$, $t=1$ adds one vertex as Lazebnik and Woldar did.
- Section 3 (pp. 5--6): Lemma 5 bounds the Turán number of
  $\mathcal H^{(r)}(2,t+1)$ by induction on $r$ from the Kővári--Sós--Turán
  bound, and the largest color class then gives the upper bounds of
  Theorems 1 and 2.
- Section 5 (pp. 8--14): algebraically defined $k$-partite and complete
  $r$-graphs and their edge decompositions (Theorems 8--10), with the Ramsey
  lower bound of Corollary 11 (p. 14); the closing remark reads the coloring
  of Theorem 4 as a modification of these constructions.

The lower bound of Theorem 1 for $K_{2,t+1}$ is the statement of Theorem 1.2
of Taranchuk's 2024 preprint, and its bound for $C_4$ contains that preprint's
Theorem 1.3, for $k$ a power of two; the
[[ramsey_theory/taranchuk_2024_new_lower_bound_multicolor_ramsey_number/_index|Taranchuk card]]
records the preprint's arXiv v2 comment that the result had already been proven
by Lazebnik and Mubayi.

## Compiled scope

The statements above were read in the manuscript named above, Theorems 1 and 4
also on the page images of pp. 2 and 3. The proofs were read but not checked
step by step; in them the manuscript's references to its own displays run one
ahead of the printed labels (the coloring rule (5) is cited as (6), the system
(11) as (12)), and read with that shift the steps match. Nothing here is
independently reviewed. The manuscript prints no copyright notice, license or
terms, and no other terms were observed for it, so the term is unstated.

**Bears on.** [[../wiki/problems/ramsey_theory/E0555/_index|#555]], at $n=2$,
as the paper whose Theorem 1 gives $R_k(C_4)\ge k^2+2$ for every prime power
$k$, odd or even; with the upper bound $k^2+k+1$, which p. 2 credits to Chung
and to Irving and states for all $k\ge1$ although it needs $k>1$, since
$R_1(C_4)=4$, the four-cycle number lies between $k^2+2$ and $k^2+k+1$ at
every prime power $k$. [[../wiki/problems/ramsey_theory/E0558/_index|#558]], at
$s=2$, as the paper whose Theorem 1 gives
$tk^2+1\le R_k(K_{2,t+1})\le tk^2+k+2$ when $t$ and $k$ are powers of one
prime, with both bounds proved in it. Neither determines an instance for every
$k$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
