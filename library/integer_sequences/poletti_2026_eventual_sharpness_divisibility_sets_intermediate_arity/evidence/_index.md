---
name: integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/evidence
title: A check of the 861 rational certificates behind Lemma 4
desc: |
  Checks, in exact rational arithmetic and by a program written from the
  proof's text, that each record of the seven certificate banks the paper
  names satisfies what the proof of Lemma 4 asks of it, and that the records
  cover the ratios n/a from r to 85 for r = 13 and to 68 for r = 14 and 15.
created: 2026-12-07T23:58:46Z
updated: 2026-12-07T23:58:46Z
---

# A check of the 861 rational certificates behind Lemma 4

[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/_index|..]]

***

The proof of [Lemma 4](../lemma_4.md) settles the ratios $p=n/a$ with
$13\le p\le85$ for $r=13$, $14\le p\le68$ for $r=14$ and $15\le p\le68$ for
$r=15$ by 861 records of rational numbers in seven banks, which the paper
names and, apart from four weights, does not print. The
[entry point](main.py) reads the author's files and checks every record
against the conditions that the proof states. It was written from the text of
the proof (pp. 3--7), not from the author's verifiers, and it proves no step
of the proof: it checks the finite calculation only.

**The input.** Seven files, the author's, unchanged:

- [rebuild152_13.json](assets/r13/rebuild152_13.json): bank B152 for $r=13$,
  277 records;
- [certificates153_scan.json](assets/r13/certificates153_scan.json): bank
  B153, 38 records;
- [rebuild154_13.json](assets/r13/rebuild154_13.json): bank B154, 6 records;
- [certificates155_13.json](assets/r13/certificates155_13.json): bank B155,
  81 records;
- [certificates152_capacity.json](assets/r14-r15/certificates152_capacity.json):
  bank B152 for $r=14$, 221 records;
- [certificates152.json](assets/r14-r15/certificates152.json): bank B152 for
  $r=15$, 213 records;
- [weights197.json](assets/weights197.json): the four weights of bank B197,
  whose 25 records are not stored; the program builds them from the weights
  as the paper describes.

They are the files of the folder `release-supplement` in the archive
`Paper4-reproduction-v1.zip` of the Zenodo record
<https://doi.org/10.5281/zenodo.24946919>, version 1.0, with the same
subfolders. They are held under the Creative Commons Attribution 4.0
International license: the record's notice `LICENSES.md`, read 2026-12-07,
licenses by name (CC-BY-4.0) "The six certificate banks in
`release-supplement/r13/` and `release-supplement/r14-r15/`, and
`release-supplement/weights197.json`". The attribution it suggests is Pablo
Poletti, *Eventual sharpness for divisibility sets of intermediate arity*
(2026), version 1.0, with the publication identifier of that version and the
revision of the archived supplement. The same notice licenses the author's
five verifier scripts under the Apache License 2.0; the scripts are not held
here.

The paper prints no digest of a single file. It identifies the supplement in
Section 6 (p. 10) by the digest of its manifest: "The script checks the
SHA-256 manifest `SHA256SUMS` and invokes the three local verifiers and the
transfer checker; no optimizer is required. The SHA-256 of the manifest itself
is (line break for readability): `5e9c91388b6b2979954c7144f68f95f5`
`49252cc2f3e4837c373f125023babd79`", and adds that "the manifest digest above
identifies the exact files". On 2026-12-07 the manifest in the archive had
that digest, each of the 13 files it lists had the digest it gives, and the
seven held files are seven of those. The manifest and the other six files are
not held. The program prints the digest of each file it reads and does not
refuse a file by its digest.

A record of an aggregate bank has the ends `lo` and `hi` of its cell of $p$,
an integer `m`, rationals `h0`, `lam` or `slope` (the proof's $\lambda$) and
`gap`, and in the files of $r=14$ and $r=15$ also `kind` (`open` for an open
interval of $p$, `point` for a single value) and `worst_t`, and for $r=14$
`excess`. A record of B153, B155 or B154 has `lo`, `hi`, a table `weights`
from row names to rationals and `gap`, and in B154 also `branch`, `q` and
`cap`.

**What is checked.** The constants are those of p. 2: $c=1/(r+1)$,
$E=200r^3$, $s=1/r+1/E$, $\rho=1-c-1/(200r^2)$, $\tau=10^{-6}$ and
$n_{\mathrm{loc}}=10^6rE$. For a phase $u\in[0,1)$ and a visit index $j$ put
$v=j+u$. The visit bound (display (1), p. 3) is

$$\min\Bigl(1,\ 1+\frac{p-(1+\rho)v+\kappa}{k}\Bigr)$$

when $1<p-v$ and $p/2<v$, with $k=\lceil p-v\rceil$ and
$\kappa=\lceil3v-2p\rceil$ if $v\ge2p/3$, and $k=\lceil2v-p\rceil$ and
$\kappa=0$ otherwise; for every other visit it is 1. The strip $0\le u<1$ is
cut by $u=0$ and by the lines $u=p+i$, $u=(2p+i)/3$ and $u=(p+i)/2$ (p. 4). A
stratum is one cut or the open band between two consecutive cuts; the strata
are numbered from zero, the cuts first and then the bands, each in increasing
phase. The number $H_{lj}$ is an upper bound of the visit bound of visit $j$
on the stratum $l$ over the cell of the record, found as described below, and
$q_l$ is the larger of the widths of the stratum at the two ends of the cell,
divided by $s$, plus $10^{-8}$.

*A. The aggregate banks* (display (3), p. 4): B152 for $r=13$ on $[16,85]$,
for $r=14$ on $[14,68]$ and for $r=15$ on $[15,68]$. Where a record names its
kind, the kind must agree with `lo` and `hi`.

1. $m$ is an integer with $2\le m$ and $m+1\le\mathrm{lo}$; for $r=13$,
   $m=\lfloor\mathrm{lo}\rfloor-1$;
2. $\lambda\ge0$;
3. with the numbers $H_{lj}$, $1\le j<m$, sorted increasingly and 1 appended
   to give $H^\uparrow_{l,i}$, $0\le i<m$, and with
   $h_l=\max_i(H^\uparrow_{l,i}-i\lambda)$ and $R=\sum_lq_l(h_l-h_0)_+$, the
   quadratic $t^2/2-(h_0+m\lambda)t+m\lambda\rho-\lambda\tau\,\mathrm{hi}-R$
   is positive for every $t\in[\rho,1]$;
4. for $r=15$, $h_0\ge h_l$ for every stratum, so that $R=0$;
5. the `gap`, `worst_t` and `excess` that a record stores are the least value
   of the quadratic, the point where it is taken and $R$.

*B. The weighted rows for $r=13$* (display (4), p. 4, and p. 5): B153 on
$[1685/128,1941/128]\cup[973/64,16]$, B155 on $[105/8,1685/128]$ and B154 on
$[1941/128,973/64]$. Here $m=\lfloor\mathrm{lo}\rfloor-1$. The unknowns are
masses $w_{lh}\ge0$ of total at most 1, one for each stratum $l$ and each
level $h$ among 0, 1 and the nonnegative $H_{lj}$ with $1\le j<m$. A record
gives weights $y$ on named rows $Aw\le b$, and the names are read as follows:

- `massMax`: the sum of all $w_{lh}$ is at most 1;
- `bandL`: the sum of the $w_{Lh}$ over $h$ is at most $q_L$, for the stratum
  numbered $L$;
- `suffixK`, which needs $1\le K<m$: the sum of
  $w_{lh}(\#\{1\le j\le K:H_{lj}<h\}-(K+1))$ is at most
  $\tau\,\mathrm{hi}-(K+1)\rho$;
- `graphG`, which needs $G\ge0$: the sum of $w_{lh}(G-h)_+$ is at most
  $G^2/2$;
- `extI_J_S_H` (B155, p. 5), for the arc of phases from cut $I$ to cut $J$,
  where an index of 7 or more means a cut one period up, of width $W<1$, and
  for a level $H\ge0$: the mass of the strata inside the arc at levels at
  most $H$, less the mass of every stratum that can meet the label arc at
  some $p$ of the closed cell, is at most $H$; the label arc is
  $(p,p+W]\bmod1$ for $S=-1$ and $[p-W,p)\bmod1$ for $S=+1$;
- `mixed` (B154, p. 5): the mass of band 9 is at most the stored `cap`, on
  the branch `holes`, or the mass of band 13 is at most 0, on the branch
  `empty`.

The conditions on a record are:

1. every weight is at least 0, and every row name is one of these;
2. $\min(0,\min_i(y^TA)_i)-y^Tb>0$, the inner minimum over all columns;
3. the `gap` that the record stores is that margin;
4. in B154, with $w_-=(\mathrm{lo}-15)/3$, $w_+=(\mathrm{hi}-15)/3$,
   $y_-=\mathrm{lo}-15$, $y_+=(\mathrm{hi}-14)/3$ and
   $R_0=\mathrm{hi}/(10^6rE)$: the stored $q$ is
   $\min(12/1000,\,w_--(1-3y_-)/10-1/10000)$ and is positive; the five
   inequalities $20q\le9(w_--R_0)$, $10q\le1/4$,
   $1-3y_-\le10(w_--q-R_0)$, $11q\le1-2y_+$ and $1/2\le11(w_--q-R_0)$ hold;
   the stored `cap` is $(w_+-q)/s+10^{-7}$ on the branch `holes` and 0 on the
   branch `empty`; and bands 9 and 13 are the intervals that p. 5 names,
   $(0,(p-15)/3)$ and $(p-15,(p-14)/3)$ in the paper's physical coordinate.

*C. The envelope bank B197* (pp. 5--6). The weights file must hold the paper's

$$(\alpha,\beta,\gamma,\zeta)=10^{-12}\,(454214438767,\ 64887776967,\
357538358933,\ 123359425333),$$

which are positive with sum 1. The range $[13,105/8]$ is split into 25 closed
cells of width $1/200$. On each cell the seven bands must have the endpoints
printed on p. 6, and each of the visits 1 to 10 must have fixed ceilings on
each band, also at the two end values of $p$. For a band and a relative phase
$x\in[0,1]$ in it, let $U_j(x)$ be the larger of the two values that the
visit bound of visit $j$ takes at the ends of the cell, clipped at 1, and with
$g_1=862061/946400$ and $g_2=23/25$ let

$$F(x)=\min\Bigl(0,\ \min_z\bigl[\alpha+\beta(\#\{j:U_j(x)<z\}-11)+
\gamma(g_1-z)_++\zeta(g_2-z)_+\bigr]\Bigr),$$

the inner minimum over $z$ among the ten $U_j(x)$ and 1. The condition on a
cell is

$$\frac1s\sum_{\text{bands}}w_{\max}I-\frac{14\cdot11\,\beta}{sE}-
R(\mathrm{hi})>0,\qquad
R(p)=\alpha\,\frac{E+11}{E+13}+\beta(\tau p-11\rho)+
\frac{\gamma g_1^2}2+\frac{\zeta g_2^2}2,$$

where $w_{\max}$ is the largest width of the band over the cell and $I$ is a
lower bound of $\int_0^1F$: the trapezoid sum with 64 parts on each interval
between consecutive crossings of the end lines and the constants 1, $g_1$ and
$g_2$.

*D. Coverage* (the table of p. 6, and p. 7):

1. in each bank of open cells, the open cells tile the range of the bank end
   to end, and its single values are exactly the endpoints of its open cells;
2. B154 has both branches on each of three equal closed cells, and the 25
   closed cells of B197 tile $[13,105/8]$;
3. the ranges of the banks of $r=13$ chain from 13 through $105/8$,
   $1685/128$, $1941/128$, $973/64$ and 16 to 85;
4. the banks stop at $p=85$ for $r=13$ and at $p=68$ for $r=14,15$, where the
   analytic tails of p. 7 begin.

The program also recomputes the numbers the paper prints: the least margin of
each bank and the counts of records (pp. 6--7); the three margins of the tails
at $a/n=1/85$, $1/68$ and $1/68$, with the positivity of the lower bounds and
the two inequalities that the paper uses for monotonicity (p. 7); the constant
$14\cdot11\beta/(sE)=1665452942153/5633500000000000$ (p. 6); and, outside the
certificate data, the values of $C$, $\varepsilon_r$ and $(r+1)M_\star(r)$ and
the digit counts of $M_\star(r)$ that
[Theorem 1](../theorem_1.md) uses (pp. 2 and 10).

**How a continuum is checked.** The bounds $H_{lj}$ and the condition of C are
statements about a continuum of values of $p$ and $u$, and they are checked
without sampling. Over an open cell a stratum is a convex set in the plane of
$(p,u)$: a quadrilateral for a band, a segment for a cut. The program takes
the center of the set, reads there whether the visit is eligible, which of the
two forms of the bound applies and the two ceilings, and then confirms all of
this on the whole set from its corners. Each ceiling argument is affine in
$(p,u)$: if its corner values all lie in $[N-1,N]$ and its value at the center
is not an integer, it lies strictly between $N-1$ and $N$ at every interior
point, so the ceiling is $N$ there; if its value at the center is the integer
$N$, all corner values must equal $N$. The two eligibility conditions and the
choice of form are confirmed in the same way. With the ceilings fixed the
bound is affine in $(p,u)$, so its supremum over the set is its largest corner
value. Where the center is not eligible the program uses the bound 1, which
always holds. For a single value of $p$ the strata are intervals and points,
and the same code applies.

The program lists every line of the three families that can enter the strip
over a cell, and refuses the cell if a line leaves the strip inside it or if
two lines cross inside it; it does not rely on the paper's statement that the
order of the lines is fixed between half-integers. The width of a band is
affine in $p$, so the larger of its two end widths is its largest width. In
condition A3 the quadratic is convex in $t$ with vertex $h_0+m\lambda$, so its
least value on $[\rho,1]$ is at the point of the interval nearest the vertex;
$p$ enters only through the term $\lambda\tau p$, which is taken at
$p=\mathrm{hi}$, where it is largest. Condition B2 is a finite minimum, taken
over every level that the visits $1\le j<m$ give; a smaller set of levels
could only raise it. For an extreme-arc row the strata inside the arc are
fixed by their indices, and the strata counted against it are found by a test
that can only add strata: a band or a cut is counted if it satisfies, each at
one end of the cell, the two affine inequalities that a meeting with the label
arc at some $p$ of the closed cell implies. Adding a stratum lowers $y^TA$, so
the margin found is a lower bound of the margin. For the closed cells of B154
and B197 the table of the open cell is used after the program has built the
strata at each of the two end values of $p$ and confirmed that each band of
positive width there, and for B154 each cut, is a stratum of that single value
with the same ceilings. At $p=13$ three bands of B197 have width zero.

In C, at a fixed relative phase $x$ of a band the phase is affine in $p$, so
the visit bound with fixed ceilings is affine in $p$ and is largest at an end
of the cell; and $F$ falls when a $U_j$ rises, so the $F$ built from the
larger end values is a lower bound of the cost at every $p$ of the cell. The
program computes every point of $(0,1)$ at which two of the end lines of the
ten visits and the constants 1, $g_1$ and $g_2$ cross. Between two consecutive
crossing points their order is fixed: each $U_j$ is one of them throughout,
each count is constant, and each positive part is linear or zero throughout.
So $F$ is there a minimum of affine functions and 0, hence concave, and the
trapezoid sum is at most its integral; the program also confirms that the 65
values it computes on each such interval are concave. The integral is at most
0, so multiplying it by the largest width of the band keeps a lower bound, and
$R(p)$ grows with $p$, so $R(\mathrm{hi})$ is its largest value on the cell.

**The result.** On 2026-12-07, on the held files, every check passed. All 861
records satisfy the conditions above: the 836 stored in the six JSON files and
the 25 cells of B197. The cells cover $p$ from 13 to 85 for $r=13$, from 14 to
68 for $r=14$ and from 15 to 68 for $r=15$, without a gap and with the
endpoints included; adjacent banks of $r=13$ share one endpoint, which both
cover. Every margin stored in the six files equals the program's, and the
least margins are the ones the paper prints (pp. 6--7):

- B197: the fraction with numerator $10203676512554210479965809136138041$
  and denominator $81404559665679650400000000000000000000$;
- B155: $61821641069130847/1135680000000000000000$;
- B153: $1949757360228421/227136000000000000000$;
- B154: $3268350365710407363899911/4798389960000000000000000000$;
- B152 for $r=13$: $28428986503/2366000000000$;
- B152 for $r=14$: $9058829/7056000000$ over its 110 open cells and
  $18118099/14112000000$ over its 111 single values;
- B152 for $r=15$: $9551961133/3600000000000$ over its 106 open cells and
  $795279181681/24300000000000$ over its 107 single values.

The counts of records are the printed ones (25, 81, 38, 6, 277, 221 and 213),
and so are the three tail margins, $3553380943/1721594550000$,
$11374634107/5818583400000$ and $4596123167/178119900000$, and the other
printed numbers named above. The program examined 5,046 strata and 179,438
visit bounds on the four JSON files of $r=13$, 12,221 columns and 162
extreme-arc rows on the three files with weighted rows, 2,656 strata on the
file of $r=14$ and 2,552 on that of $r=15$, and 525 intervals between
crossings in B197. In the file of $r=14$ three cells are shorter than the
rest, $(15,121/8)$, $(121/8,61/4)$ and $(61/4,31/2)$, and the second has
$m=13$, not $\lfloor\mathrm{lo}\rfloor-1=14$, which the text allows for
$r=14$. The correction $R$ is zero on all 277 records of $r=13$ and nonzero on
2 of the 221 records of $r=14$.

The author's five verifier scripts, and the log of a run of them that the
archive includes, were read in full only after the program had been written
and had passed on every file; none of them was run. They read the row names as
the program does, and the log's 25 margins of B197 and its counts of strata,
visit bounds, columns and extreme-arc rows equal the program's. After that
reading the program was changed in two ways only, to count and print what it
examines and to guard its controls against a malformed file; no condition and
no reading changed. It was then given this corpus's shared argument parser and
check harness, which changed how it takes its argument and prints its verdict
and changed no check: its output on the held files is line for line what it
was, the first and the last line apart.

**One reservation, and other readings.** The paper names the kinds of rows of
B153, B155 and B154 (125 records) but does not define the row names that the
three files use, so those files cannot be checked from the paper's text alone.
The names were read as listed under B. Under that reading all 125 stored
margins, and the three least margins that the paper prints for these banks,
are reproduced exactly; that agreement is the evidence for the reading. Other
readings were tried outside the retained run. With `suffixK` read as $K$
periods, no record of B153 or B155 has a positive margin. With `graphG` read
as the tangent row with coefficient $G-h$, which the paper calls "also valid"
(p. 4), no record of B153 has one. With `bandL` numbered in order of phase,
the 6 records of B153 that have such a row and the 6 of B154 have none. With
$S=-1$ in `extI_J_S_H` read as the arc $[p-W,p)\bmod1$, or with those rows
left out, no record of B155 has one. With `mixed` put on the other band, no
record of B154 has one. With the right side $(E+11)/(E+13)$ of Lemma 2 in the
place of 1 in `massMax`, every margin stays positive but no stored margin is
reproduced. Whether the two cuts at the ends of an arc count among its strata
changes no margin; the program counts them.

Four smaller points are also readings. The text gives the levels of the
columns without the range of $j$; the program takes $1\le j<m$, the most
demanding choice. The text does not say which $p$ enters the right side of a
suffix row on a cell; the program takes `hi`, the choice that is valid on the
whole cell, and the stored margins agree. The file of $r=13$ has no `kind`,
and a record with `lo` equal to `hi` is taken as a single value; a wrong
reading of the fields of the aggregate files would show as a failure of
condition A5, and there is none. The file `weights197.json` also holds a
`center` and a `gap` that the paper does not mention; no condition of the
proof uses them and the program does not read them.

**Controls.** The program alters records in memory and requires each altered
record or bank to be refused: 24 controls, over every bank and every family of
conditions (a bound raised or lowered, $m$ raised, a weight changed, dropped,
added or made negative, $q$ or `cap` changed, a branch relabeled, a cell moved,
shortened or removed, the envelope weights exchanged or shifted). All 24 are
refused. Outside the retained run, a copy of the data with one digit changed,
$h_0$ of the first open record of $r=15$ from $15627/40000$ to $15627/40001$,
was refused: 860 of 861 records pass, and the program exits nonzero.

**Limits.** The check shows that the files satisfy the conditions above and
that their cells cover the three ranges. That these conditions exclude every
$p$ of the ranges rests on displays (1) and (2), on Lemmas 2 and 3, on the
derivation of the extreme-arc rows, on the argument about sums of residues for
B154, on the passage from the sum over classes to the integral for B197 (p. 6)
and on the analytic tails; all of this was read here and none of it is checked
by the program. Nor is the rest of the paper, which derives Theorem 1 from the
lemma: the program recomputes the printed constants of that theorem, and that
is arithmetic only. The reading of the row names in the three files of
weighted rows is an interpretation, supported by the exact agreement of 125
stored margins. The program is a single implementation, and its agreement with
the author's verifiers is known from reading them and the log, not from
running them. It runs no search and proves nothing about a set of integers;
the thresholds of Theorem 1 have more than 40 digits, so no computation tests
the theorem in its own range.

All arithmetic is exact, on Python integers and fractions. Dependencies are the
standard library and the root `tools` package in the repository environment.
Run from the repository root with its supported Python version and root
environment:

```bash
uv sync --group test --group lint --group type
uv run --no-sync python library/integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/evidence/main.py
uv run --no-sync python -O library/integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/evidence/main.py
```

The program reads the held files; a path to another copy of the folder `assets`,
given as its argument, is read in its place. The run takes about a quarter of
a minute and has no reduced mode. A failed check exits nonzero, also under
`-O`.
