---
name: additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/theorem_1_1
title: "Theorem 1.1 (p. 1): a minimal asymptotic basis of order 2 with A(x) = C sqrt(x) + O(1)"
desc: |
  Bhalla constructs a minimal asymptotic basis of order $2$ with
  $A(x)=C\sqrt x+O(1)$ for some $C>0$. Its increasing enumeration
  satisfies $a_k\sim C^{-2}k^2$.
created: 2026-10-08T17:41:31Z
updated: 2026-12-22T03:53:47Z
---

***

## Statement

Setting (p. 1). A set $A\subset\mathbb N$ is an asymptotic basis of order $2$
when every sufficiently large integer lies in $A+A$, and it is minimal when
no proper subset of $A$ is still an asymptotic basis of order $2$. Here
$A(x)$, which the paper uses without defining it, is the number of elements
of $A$ up to $x$. For $a\in A$ the paper sets

$$
P_a=\{n:\ n=a+b\text{ for some }b\in A,\ n\notin(A\setminus\{a\})+(A\setminus\{a\})\},
$$

the sums destroyed by removing $a$, and observes that $A$ is minimal when
every $P_a$ is infinite, since removing $a$ then leaves infinitely many
arbitrarily large elements of $P_a$ unrepresented.

**Theorem 1.1** (p. 1). For some $C>0$ an order-two minimal asymptotic
basis in $\mathbb N$ has bounded counting error $A(x)-C\sqrt x$. Its
elements in increasing order therefore satisfy $a_k\sim C^{-2}k^2$.
The theorem requires one such $C$. Bhalla does not optimize it (p. 2).

## Proof pointer

Sections 2 to 8, pp. 2–17. The basis is the union of the finite sets
at the ends of the epochs. In epoch $j$ a large square $X_j$ is reserved
as a witness for a previously inserted element $u$. Covering blocks use
quotient–remainder grids (Lemma 3.2, p. 5, with the separating code of
Lemma 2.1, pp. 2–3) to represent the next range of sums except $X_j$.
A lower seam (Lemma 4.1, p. 7) goes in below $X_j$, and the release element
$b_j=X_j-u$ makes $X_j=u+b_j$ the unique unordered representation.
Each open square shell $\mathcal H_r=[r^2,(r+1)^2)\subset[1,X_j)$ with
$r\ge r_*$, for a fixed cutoff $r_*$, is then filled to a prescribed count
$q_r=\lfloor C(r+1)\rfloor-\lfloor Cr\rfloor$ without a second
representation of $X_j$ (Lemma 5.3, p. 9, with the forced-shell bound
Lemma 6.3, p. 11). No element up to $X_j$ is added afterwards, so the
representation stays unique (Lemma 6.5, p. 12), and an upper seam covers
the sums near $2X_j$ together with the lower seam.

The intervals join exactly. Writing $H_j=\lfloor\gamma X_j\rfloor$,
the ordinary interval ends just before $2X_j-H_j$ and the seam covers
$[2X_j-H_j,2X_j+H_j)$. The next interval starts at $2X_j+H_j$.
Release restores the only skipped value $X_j$. This gives coverage
of $[N_0,\infty)$. Each new element enters a permanent list once.
The schedule runs through successively longer initial segments of
the list, so every element serves as $u$ infinitely often and every
$P_a$ is infinite (pp. 14, 16–17).

For $R=\lfloor\sqrt x\rfloor\ge r_*$ the complete large shells
contribute $\lfloor CR\rfloor-\lfloor Cr_*\rfloor$ points. The last
shell adds at most $\lceil C\rceil$. Thus $A(x)=C\sqrt x+O(1)$, and
$A(a_k)=k$ gives $a_k=C^{-2}k^2+O(k)$.

## Proof qualifications

The following choices and corrections are the reviewer's.

- In Lemmas 3.1 and 3.2 use integral offsets and complementary integer
  halves of $N$. For odd $N$ the two same-side center sums are
  $N\pm1$. The linear margins absorb the bounded rounding errors.
  The second progression on p. 7 has spacing $p+1$, so the lower
  bound $p$ used for local counts still holds.
- For Lemma 4.1 (pp. 7–8) take $G=100$, $\gamma=10^{-6}$,
  $H=\lfloor\gamma T\rfloor$, $h=\lfloor T/200\rfloor$ and
  $\delta=h/T$. For all large integer $T$, $(4G+10)H<h$ and
  the offsets $3h$ and $\rho GH$ are integers. Opposite shifts
  cancel. For the theorem one can also fix $\delta=1/200$ and take
  all heights to be squares of multiples of $200$.
- On pp. 6 and 8 the number of integer shifts of magnitude at most
  $R$ is $2\lfloor R\rfloor+1$. Use this denominator for $R=\tau L$
  and $R=\delta T$, respectively. For fixed forbidden-set bounds,
  four independent copies per target and a union bound give failure
  probabilities $O_{C_F,\tau}(L^{-1})$ and $O_{C_F}(T^{-1})$. Different
  targets need no independence.
- Apply Lemma 5.2 only for $r\ge1$. Before using Lemma 5.3 (p. 9)
  check that the shell has at most $q_r$ points. Lemma 6.3 bounds
  the count by $B_0$ independently of the density. Only the preceding
  upper seam can carry over, with at most one initial point at the
  first boundary. Choose $C>B_0+150$ and
  $C^*>\max(B_0+200,\lceil C\rceil)$ before fixing $C_F$ and the
  initial height. The previous height must already ensure sufficient
  block length. When filling, exclude the closed boundary point, the
  midpoint, occupied points and the reflections of all present points
  about $X_j/2$. Update after each addition.

The converse suggested by the abstract is false. The reviewer takes
a sufficiently large integer $C$ and targets $C+1$ for square indices
$r$ and $C$ otherwise. The same bounds allow these targets, preserving
coverage and minimality. The extra points give
$A(x)=C\sqrt x+x^{1/4}+O(1)$. The limit $a_k/k^2\to C^{-2}$ survives
even though the error from $C\sqrt x$ is unbounded.

## Read depth

Proof verified for Theorem 1.1 with the qualifications above. The
[[../wiki/problems/additive_bases/E0326/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
checks the proof on pp. 1–17, including the finite lemmas and their
application in every epoch. The
[[../wiki/problems/additive_bases/E0326/claims/evidence/verify/whole_claim/grade|independent grade]]
confirms the conclusion with the reviewer's integer choices and shift
counts. The manuscript is unrefereed. The review excludes the historical
literature and the reported formalization.

## Dependencies

None in the corpus.

**Source.** Aron Bhalla, A Regularly Thin Minimal Asymptotic Basis of Order
Two, manuscript linked on 14 June 2026, as identified on the
[[additive_bases/bhalla_2026_regularly_thin_minimal_asymptotic_basis_order/_index|source card]].

## Bears on

- [[../wiki/problems/additive_bases/E0326/_index|Problem 326]] asks for
  a minimal basis of order $2$ with a nonzero ratio limit. Theorem 1.1
  supplies one with $a_k/k^2\to C^{-2}>0$.
