---
name: integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/lemma_4
title: "Lemma 4: no retained member at most n/r in a set with property P_r and dense suffixes, r = 13, 14, 15"
desc: |
  States, for r = 13, 14 and 15, that in a set with property P_r, maximum n
  at least 2 * 10^8 r^4 and every suffix of density at least a fixed number
  below 1/(r+1), every member that the trimming of Lemma 2 keeps is larger
  than n/r; the proof settles the ratios n/a up to 85 for r = 13 and up to 68
  for r = 14 and 15 by 861 rational certificates in seven banks.
created: 2026-12-07T23:58:46Z
updated: 2026-12-07T23:58:46Z
---

***

## Statement

A finite set $B$ of positive integers has property $\mathcal P_r$ when no
member of $B$ divides a sum of exactly $r$ strictly larger members of $B$,
repetitions allowed (Section 1, p. 1). For a member $a$ of a set $B$ with
maximum $n$, write $C_a$ for the set of residues modulo $a$ of the members of
$B\cap(a,n]$ (Section 3, p. 2). Fix $r\in\{13,14,15\}$ and put

$$c=\frac1{r+1},\quad E=200r^3,\quad s=\frac1r+\frac1E,\quad
\rho=1-c-\frac1{200r^2},\quad \theta=\rho s,\quad \tau=10^{-6},\quad
n_{\mathrm{loc}}=10^6rE$$

(Section 2, p. 2). The paper states that $0<\theta<c$ (p. 7).

**Lemma 2** (flexible trimming, p. 2). Let $B$ be a nonempty finite set of
positive integers with property $\mathcal P_r$. One can remove at most $E$
members of $B$ and obtain a set $G$ with $|C_a|\le sa$ for every $a\in G$;
and every $a\in G$ other than the maximum of $B$ has $a\ge E$ and
$|C_a|/(sa)\le(E+r-2)/(E+r)$. The proof chooses $G$ as follows. For a member
$a$ other than the maximum, let $H$ be the stabilizer of the $r$-fold sumset
$rC_a$ in $\mathbb Z/a\mathbb Z$ and $e=a/|H|$; for the maximum put $e=a$.
Then $G$ is the set of members with $e\ge E$.

**Lemma 4** (p. 3). Let $B$ be a finite set of positive integers with property
$\mathcal P_r$ and maximum $n\ge n_{\mathrm{loc}}$ such that
$|B\cap(u,n]|\ge\theta(n-u)$ for every $0\le u\le n$. Let $G$ be the trim of
Lemma 2, chosen as above. Then $G$ has no member at most $n/r$. In particular,
at most $E$ members of $B$ are at most $n/r$.

The paper notes that the condition at the integers $u$ implies it at the real
ones (p. 3).

**Source.** P. Poletti, *Eventual sharpness for divisibility sets of
intermediate arity*, Zenodo DOI 10.5281/zenodo.24946919, version 1.0
(7 December 2026), 11 pp.; Lemma 4, p. 3, and its proof, pp. 3--7, with
Lemmas 2 and 3 and displays (1) and (2), pp. 2--3. An AI-assisted preprint,
not peer reviewed (see the
[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/_index|card]],
which names the edition read).

**Read status.** Claims checked: the statement was read clause by clause on
the print on 2026-12-07. The proof was read step by step on 2026-12-07 by two
readers working apart, each recomputing every explicit constant, and no error
was found; that reading is not a filed check. The readers examined the
argument that leads to the finite calculation of Step 4 below, not the
author's files. That calculation is rechecked under
[evidence/](evidence/_index.md), on the files the author published. One reader
also rebuilt parts of it from the paper's text alone: the tails of Step 5 and
the envelope window of $r=13$, with the paper's printed margins obtained
exactly, and certificates of the aggregate kind, found anew, with positive
margins on the whole of $[16,85]$ for $r=13$ and of $[15,68]$ for $r=15$, and
on $[14,68]$ for $r=14$ except on the open cell $(15,31/2)$, where the search
succeeded only after the cell was cut in three. The three banks of weighted
rows for $r=13$ (B153, B154 and B155 below, for $105/8\le n/a\le16$) were not
rebuilt: for them the check under [evidence/](evidence/_index.md) is the only
one made here.

## Proof pointer

Pages 3--7, five steps. Suppose $a\in G$ with $a\le n/r$, and write $p=n/a$,
so that $p\ge r$, $C=C_a$ and $A_0=sa$. No sum of $r$ members of $C$ is zero,
and $|C|\le A_0$. For $x\in C$ let $Z_x=\{y\in C:x+y\notin C\}$ and
$z_x=|Z_x|/A_0$, and put $t=|C|/A_0$.

*Step 1, the visit bound* (display (1), p. 3). The members of $B$ in the class
$x$ modulo $a$ are among the numbers $b=n-va$ with $v=j+u$, where
$u=(p-x/a)\bmod1$ is the phase of $x$ and $j=0,1,\ldots$; the paper calls $b$
the visit with index $j$. If such a $b$ lies in $G$ and $a<b<n/2$, counting
$B\cap(b,n]$ by residues modulo $b$, of which there are at most $sb$, gives

$$z_x\le\min\Bigl(1,\ 1+\frac{p-(1+\rho)v+\kappa}{k}\Bigr),$$

with $k=\lceil p-v\rceil$ and $\kappa=\lceil3v-2p\rceil$ if $v\ge2p/3$, and
$k=\lceil2v-p\rceil$ and $\kappa=0$ otherwise.

*Step 2, two budgets* (Lemma 3 and display (2), p. 3). Lemma 3, a count of
edges in a directed graph without directed triangles, gives
$\sum_{x\in C}z_x/A_0\ge t^2/2$ and
$\sum_{x\in C}(g-z_x)_+/A_0\le g^2/2$ for every $g\ge0$. For an integer $m$
with $m+1\le p$, the density of the suffix above $n-ma$ gives $t\ge\rho$, and
if $d_x$ counts the periods $(n-(j+1)a,\,n-ja]$, $0\le j<m$, in which the
class $x$ has no member of $G$, then

$$\sum_{x\in C}\frac{d_x}{A_0}\le m(t-\rho)+\tau p,$$

where $\tau p$ bounds $E/A_0$ because $n\ge10^6rE$; the same holds for any
part of these periods.

*Step 3, the phase partition* (p. 4). The conditions and the ceilings of
Step 1 change only on the lines $u=0$, $u=p+i$, $u=(2p+i)/3$ and $u=(p+i)/2$
with $i$ an integer, and the order of these lines is fixed while $p$ stays
between two consecutive half-integers. Over a cell of values of $p$ the strip
$0\le u<1$ splits into the lines themselves and the open bands between them,
the strata. For a stratum $l$ and a visit index $j$, a number $H_{lj}$ bounds
the right side of Step 1 over the stratum and the cell, and the classes whose
phase lies in the stratum number at most $q_lA_0$, where $q_l$ is the largest
width of the stratum over the cell divided by $s$, plus $10^{-8}$.

*Step 4, the finite ranges* (pp. 4--7): $13\le p\le85$ for $r=13$,
$14\le p\le68$ for $r=14$ and $15\le p\le68$ for $r=15$. The paper divides
them among seven banks of records (table, p. 6), 861 records in all (p. 7):

- B152, aggregate certificates (display (3), p. 4), for $r=13$ on $[16,85]$
  (277 records), for $r=14$ on $[14,68]$ (221) and for $r=15$ on $[15,68]$
  (213). A record gives a cell of $p$, an integer $m$ and rationals $h_0$ and
  $\lambda\ge0$. Summing a bound $z_x\le h_l+\lambda d_x$ over the classes
  and using Step 2 gives
  $t^2/2-(h_0+m\lambda)t+m\lambda\rho-\lambda\tau p_{\mathrm{hi}}-R\le0$,
  where $h_l$ comes from the sorted bounds $H_{lj}$ of the stratum and
  $R=\sum_lq_l(h_l-h_0)_+$; the record excludes its cell when the left side
  is positive for every $t\in[\rho,1]$.
- B153, for $r=13$ on $[1685/128,1941/128]\cup[973/64,16]$ (38 records).
  The classes are sorted into columns by stratum and by a level of $z_x$, with
  masses $w_{lh}\ge0$; the mass, band, suffix and stop-loss bounds of Steps 2
  and 3 are linear rows $Aw\le b$, and a record gives nonnegative weights $y$
  on rows with $\min(0,\min_i(y^TA)_i)-y^Tb>0$ (display (4), p. 4); then no
  masses of total at most 1 satisfy the rows.
- B155, for $r=13$ on $[105/8,1685/128]$ (81 records): the same, with further
  rows that bound the mass of the classes of small $z_x$ in an arc of phases
  by a level plus the mass of a second arc (the extreme-arc rows, p. 5).
- B154, for $r=13$ on $[1941/128,973/64]$, in three equal closed cells
  (6 records). An argument on sums of residues (p. 5) shows that either one
  band, numbered 13, holds no class, or another, numbered 9, has mass at most
  an explicit bound; each alternative adds one row and has a certificate of
  the kind of display (4).
- B197, for $r=13$ on $[13,105/8]$, in 25 closed cells of width $1/200$
  (pp. 5--6). Four printed weights combine the budgets of Step 2 into one
  inequality over the classes, and a lower bound for the integral over the
  phase of a cost per class, less two explicit corrections, must be positive
  on each cell.

The paper prints the least margin of each bank (pp. 6--7) and the four weights
of B197; it does not print the records. This is the one place where the
paper's results rest on a computation that its text does not contain. The
paper identifies the supplement that holds the files by the SHA-256 digest of
its manifest (Section 6, p. 10).

*Step 5, the tails* (p. 7): $a/n\le1/85$ for $r=13$ and $a/n\le1/68$ for
$r=14,15$. In a window of periods that lies between about $19n/80$ and
$49n/120$, Lemma 3 gives a visit in $G$ with $z_x$ above a lower bound, and
Step 1, with each ceiling replaced by its argument plus one, gives an upper
bound for it. The
lower bound exceeds the upper one, with margins $3553380943/1721594550000$,
$11374634107/5818583400000$ and $4596123167/178119900000$ at $a/n=1/85$,
$1/68$ and $1/68$ for $r=13$, $14$ and $15$, and a monotonicity argument
carries the comparison to every smaller $a/n$.

What a record of each bank must satisfy for Steps 1 to 3 to exclude every $p$
of its cell, as this corpus reads the proof, is listed bank by bank on
[evidence/](evidence/_index.md), which checks those conditions on the
published files and checks that the cells leave no $p$ of the three ranges
uncovered. One point of that reading goes beyond the paper's text: the paper
names the kinds of rows of B153, B154 and B155 but does not define the row
names that the three files use, so the names were read as the evidence page
says. That reading reproduces exactly all 125 margins stored in those files;
the evidence page says what the other readings that were tried give.
