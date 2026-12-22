---
name: additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order
title: A Regularly Thin Minimal Asymptotic Basis of Order Two
desc: |
  Constructs a minimal asymptotic basis of order two whose counting function
  equals C times the square root of x plus a bounded error.
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-12-22T15:45:14Z
---

# A Regularly Thin Minimal Asymptotic Basis of Order Two

[[additive_bases/_index|..]]

[[additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/theorem_1_1|theorem_1_1]]: Bhalla constructs a minimal asymptotic basis of order $2$ with
$A(x)=C\sqrt x+O(1)$ for some $C>0$. Its increasing enumeration
satisfies $a_k\sim C^{-2}k^2$.

***

Aron Bhalla, *A Regularly Thin Minimal Asymptotic Basis of Order Two*,
unrefereed manuscript, 17 pages. Bhalla announced the result on
20 May 2026. The edition read here is the undated revision linked in
the [14 June post](https://www.erdosproblems.com/forum/thread/326#post-6969).

**Source.** The manuscript is available at
<https://drive.google.com/file/d/1VKaFmiMWWMW7NME-L47HVGSWOoBt9sug/view>.
The link was read on 2 October 2026. The copy retrieved on 22 December
2026 matches the print supplied for review. The link states no terms.
There is no license notice on p. 1 or pp. 16–17 and no publisher page.

**Read status.** Proof verified for Theorem 1.1 with the integer choices
and corrected shift counts in the
[[../wiki/problems/additive_bases/E0326/claims/evidence/verify/whole_claim/report|independent review]].
The review covers the construction and deduction on pp. 1–17. It
excludes the converse suggested by the abstract and the formalization
reported separately by Bhalla.

**Construction.** Bhalla asks whether the quadratic growth in Cassels's
construction is compatible with minimality. Earlier thin minimal bases
discussed on pp. 1–2 have oscillating counting functions of order
$\sqrt x$. Here each epoch reserves a square $X$ as a witness for an
earlier element $u$. Blocks cover the next range of sums while avoiding
$X$. Adding $X-u$ then makes $u+(X-u)$ the only unordered representation
of $X$. Each sufficiently large square shell below $X$ is filled to its
prescribed count. The prefix through $X$ then stays fixed. Two sets on
opposite sides of $X$ cover the join near $2X$ (Lemma 4.1, pp. 7–8).
The lower set goes in before $X-u$, the upper set after closure.
Sections 7 and 8 (pp. 12–17) show how to repeat these steps so every
element becomes indispensable and the counting error stays bounded.

**Bears on.** [[../wiki/problems/additive_bases/E0326/_index|Problem 326]]
has an affirmative answer because the minimal basis in Theorem 1.1
satisfies $a_k/k^2\to C^{-2}>0$.

**Results.**

- [[additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/theorem_1_1|Theorem 1.1]]
  (p. 1): for some constant $C>0$ there is a minimal asymptotic basis
  $A\subset\mathbb N$ of order $2$ with $A(x)=C\sqrt x+O(1)$, so
  $a_k\sim C^{-2}k^2$; the page also records the paper's minimality criterion
  (p. 1), that $A$ is minimal when removing any one element destroys
  infinitely many sums.

Lemma 2.1 (pp. 2–3), for every $M\ge1$, gives subsets
$\Gamma_1,\ldots,\Gamma_M$ of $\{1,\ldots,R_0(M)\}$ such that for all
disjoint $I,J\subset\{1,\ldots,M\}$ with $I\cup J\neq\varnothing$ some
$\lambda$ lies in $\Gamma_j$ for every $j\in J$ and in no $\Gamma_i$ with
$i\in I$. Lemma 3.2 (p. 5), with $B$, $D$ depending only on $M$ and for all
sufficiently large $L$, covers an interval $J=[N,N+L)$ outside a protected
set $P\subset J$ by $S+S$ while keeping $P\cup Q$ out of $S+S$, for
$\lvert P\rvert+\lvert Q\rvert\le M$ and $Q\cap J\subset P$, avoiding a
forbidden set of at most $C_F\sqrt L$ points, with $\lvert S\rvert\le B\sqrt L$
and $S\subset[N/2-DL,N/2+DL]$.

Lemma 5.3 (p. 9) assumes a uniform bound $C_*$ on the number of points
in any square shell and at most $q_r$ points already in the shell to
be filled. For a sufficiently large shell below $X$ it reaches the
integer target $q_r=O_C(1)$ without creating a second representation
of a uniquely represented $X$. Lemma 6.3 (pp. 11–12) bounds the number
of points forced into a shell before filling, independently of $C$.
This lets Bhalla choose all targets above that bound. Lemma 6.5 (p. 12)
keeps a unique representation of $n$ unique when no element at most
$n$ is added later.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
