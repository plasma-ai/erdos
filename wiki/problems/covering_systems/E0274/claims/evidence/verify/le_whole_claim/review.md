---
name: problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/review
title: "Independent examination of Theorem 1 for Problem 274"
desc: |
  On 23 December 2026 UTC the referee found no counterexample or essential
  gap in Le's Theorem 1 with the reconstructed bounds. The verdict was
  refutation-failed for non-solvable groups of order at most 40319.
created: 2026-12-23T00:49:42Z
updated: 2026-12-23T00:49:42Z
---

# Independent examination of Theorem 1 for Problem 274

***

## Subject and independence

**Reviewer.** Independent mathematical referee, GPT-6. Examination on
2026-12-23 UTC. I took the refutation charge in [assignment.md](../../assets/le_whole_claim/assignment.md).
This is an outside theorem, with no native tier or batch.

**Subject.** Theorem 1, lines 34 to 48 of Nguyen Vu Le's paper of 4 December
2026, with the proof, supporting notes and source text at the external
revision linked in the assignment. The scope is all finite non-solvable groups
through order 40319, with at least two left cosets in a disjoint partition.
The conclusion concerns equal indices at distinct positions. The assignment's
line ranges identify the read-only extraction frozen on 2026-12-23. The
submitted paths below are relative to its linked
`programs/herzog-schonheim/` directory. The packet preserved those relative
paths and line numbers. I read all included paper and note text.

| Source | Included lines, inclusive |
| --- | --- |
| `paper/hs40319.tex` | 1 to 27, 31 to 41, 43 to 49, 51 to 211, 221 to 230, 232 to 234 |
| `shell/CORES.md` | 1, 21 to 98, 148 to 161, 165 to 182 |
| `shell/MIXED.md` | 1, 15 to 49, 59 to 79, 97 to 141 |
| `shell/SHELL.md` | 1, 7 to 14, 29 to 66, 69 to 138 |
| `shell/NONSOLVABLE.md` | 1, 42 to 99, 114 to 138 |
| `shell/NONSOLVABLE20000.md` | 1, 7 to 14, 20 to 29, 37 to 44, 47 to 58, 60 to 103 |
| `shell/NONSOLVABLE40319.md` | 1, 7 to 14, 20 to 34, 37 to 50, 62 to 124, 126 to 137 |

The assignment includes the complete texts `shell/lean/K235Full.lean`,
`shell/lean/MixedFull.lean` and `shell/lean/ShellGen.lean`. My reading of
those files was selective, as detailed below. The source-reading record under
Premises identifies the other inputs. The original source files are external
and can be located from the assignment. I did not copy the papers or the
submission into this report directory.

**Independence.** I started with a fresh assignment, with no authorship,
collaboration, prior use of the claim or previous evaluations. The frozen
packet stayed read-only and I relied on the commissioner's extraction. I
checked that the local assignment matched it. I used the supplied rules
(`rules/verification.md`, `rules/evidence.md`, and the evidence and scrutiny
provisions of `rules/anatomy.md`), workflow instructions, the stated source
set, the specified GAP distribution and local computing tools. I used my own
temporary workspace and independent implementations. I did not search the web,
repositories or conversation history, execute submission code, open excluded
files, inspect author logs or certificates, or get mathematical feedback. The
same isolated context and workspace continued after a pause. I received no
excluded content.

**Independent evidence.** This report gives the derivation. The full
[checker](util/referee/check.py) regenerates its inputs, checks the bounds and
compares them with [the subgroup data](util/referee/assets/cores.txt) and
[the case list](util/referee/assets/pairs.csv). From the folder containing this
report, with `GAP` exported as the path to the supplied GAP 4.16.1 executable,
run

```sh
python3 -I -B util/referee/check.py
```

If that executable is already named `gap` on PATH, the environment variable is
optional. The control-only command is `python3 -I -B util/referee/check.py --quick`.
It cannot establish the census. The full command needs the distribution's
packages including PerfGrp 1.0.0, Python 3.11 or later and `c++` with C++20.
I used Python 3.13.12 and Apple Clang 21. The full run took about 150
seconds. The checker passes the GAP options
`-q -r -R --quitonbreak` and builds its own C++ search in temporary storage.
This standalone examination uses local checks and argument parsing because
the native repository tools are outside the permitted reading set.

## Restatement

Given a finite group $G$ whose derived series does not reach the identity,
with $|G|\le40319$, choose any integer $k\ge2$, any $k$ subgroups
$H_i\le G$, and any $g_i\in G$. If the sets $g_iH_i$ are pairwise
disjoint and have union $G$, then two different $i,j$ satisfy
$[G:H_i]=[G:H_j]$. Neither normality nor distinctness of the subgroups is
assumed. There is no claim about which index repeats.

I interpret the paper's phrase “a part contains $F$” to mean $F\le H_i$.
This is the meaning of a universal part in `SHELL.md` lines 33 to 35 and
of the Lean conclusions. A translated coset with this property is a union of
fibers. Literal set containment would force the identity into every part.

## Premises and source reading

No native ledger statement occurs as a premise, including in the reduction,
small-order cases or the final consequences. There is no standing to import
or pending promotion. The inputs below are the versions linked in the
assignment, read on 2026-12-23. I checked cited statements against the
rendered PDF pages as well as using the accompanying text files.

* **Margolis and Schnabel**, arXiv:1803.03569v1,
  `references/margolis_schnabel.pdf` and its `.txt`. Claims checked, PDF
  page 1, HSC formulation and Theorem A. The stated bound is strictly
  below 1440 for any group. Nontrivial partitions into left cosets of
  finite-index subgroups cannot have pairwise distinct indices. I rely on
  this result for the group below 1440 and for the quotient below 672.
  I did not reconstruct its proof.
* **Sun**, arXiv:math/0306099v2, `references/sun.pdf` and its `.txt`.
  Claims checked at pages 4 and 6. I also read the induction in the text
  of pages 8 and 9, and give the needed case independently below. Theorem
  3.1 assumes $H\le G_j\le L$ with $[L:H]$ finite. Either the
  $G_j$ are subnormal or there is a composition series from $H$ to
  $L$ with prime order factors. For arbitrary left translates, the number
  of $H$-cosets in their union is at least the count of integers
  $a$ with $0\le a<[L:H]$ divisible by one or more $[L:G_j]$. We use $H=1$
  and $L=G/F$, finite solvable, so the second hypothesis holds. No
  covering hypothesis is needed. The empty family gives zero on both sides.
  Sun's Lemma 2.1 in this version concerns subnormal subgroups and
  divisibility of an intersection index. It is the wrong locator for F1.
  F1 has a separate proof below.
* **Menon**, arXiv:2611.11002v1, `references/menon.pdf` and its `.txt`.
  I inspected PDF pages 3 to 5 and 10 and the surrounding hypotheses in
  the text of pages 6, 7 and 9. Lemma 2.1 states F1 for finite groups.
  Theorem 2.4 specializes Sun to a nonempty finite coset family in a
  solvable group. Lemma 2.5 concerns positive integers supported on a
  fixed finite set of primes. I verified its inclusion-exclusion proof.
  Definition 3.1 and Lemma 3.2 use a solvable ambient group. I checked their
  quotient and preimage arguments, which need only quotient solvability.
  Lemma 6.1 is in a special largest-prime-7 setting. I checked only the
  first assertion and its proof. Simultaneous fiber incidence implies
  non-coprime local indices. The derivation below removes the extra ambient
  hypotheses. The bibliography distinguishes Sun [17] from [18], the supplied
  2004 paper. I did not inspect [17]. The proof does not require Menon's
  solvable-group theorem. A claim that the submission makes no use of Menon's
  work at all would be misleading. The notes attribute identities and the Lean
  files acknowledge adapted code.
* **GAP 4.16.1 and PerfGrp 1.0.0.** I checked the claims and scope in
  `references/perfgrp.txt`, chapter 1, especially 1.1-1 through 1.1-4,
  1.2 and 1.3. The catalogue claims coverage up to isomorphism below two
  million. The two missing distributed data orders are 1376256 and 1966080.
  The order counts and permutation realizations used here lie well inside
  coverage. I trust the catalogue, its translation to groups and the GAP
  operations for subgroups, automorphisms, isomorphisms and constructions.
  I did not prove the classification, verify the implementation or audit the
  compiler, interpreter or hardware. A successful count lookup alone would
  not establish catalogue completeness.

**Formal text.** I inspected the declaration lists and selected definitions,
statements and proofs. In `ShellGen.lean` see `Group.ExactCovering` at 117
to 125, smoothness and local index at 2815 and 3220 to 3229, and
`ShellGen.fibre_count`, `shell_general`, `shell_single` at 4990 to 5245.
The exact cover has left translates, disjointness and coverage. The local
index uses $H_i\cap F$ inside $F$. The general theorem assumes the
local bound and the class budget and concludes $F\le H_i$. In
`K235Full.lean` I checked the quotient Sun interface at 3416, `K235.k235`
at 3849 and `k235_subcase` at 4041, which adds a trivial common core.
In `MixedFull.lean` I checked the divisor counts, shell and strict criterion
at 4081 to 4104 and the interfaces of `Mixed.sun_count`, `mixed_crit` and
`mixed_product` at 4578, 4618 and 4863. They have the expected quotient
solvability and finite inequalities. The product theorem takes the linear
bound as input. No toolchain, manifest or replay is part of this mathematical
check. I did not check the full Lean bodies, compilation, axiom claims or
registry status. No formal result is assumed.

## Weakest steps and independent derivation

### 1. From disjoint cosets to strict shell bounds

Write $n=|G|$. The derived series stabilizes in finitely many decreases
of order. Its stable term $F$ is nontrivial, characteristic and perfect.
The quotient $Q=G/F$ is solvable. Put $f=|F|$, $r=n/f$.
If $F\le H_i$ for all parts, every fiber is wholly assigned to one part,
so the images form a partition of $Q$ with unchanged indices and number
of parts. The catalogue gives $f\ge60$, hence $r\le671$, and Theorem A
rules out distinct indices.

Here is a derivation of the exact version of Sun's bound used in the proof.
For a finite set of subgroup orders $R$ let $D(R)$ be the set of their positive
divisors, and let $M(R)=\sum_{d\in D(R)}\varphi(d)$. This counts the union
of the corresponding cyclic subgroups in a cyclic group of any common multiple
order, by counting elements of order $d$. In particular it counts the
residues divisible by at least one corresponding index. By projecting a
cyclic group of $p$ times that order onto the original cyclic group,
$M(pR)=pM(R)$. Induct on solvable group order, starting with the trivial
group. Cut by a normal subgroup of prime index $p$, available from a simple
solvable quotient. Each coset in the family lies in one fiber or meets every
fiber in a translate of the intersection subgroup. Let $R$ be the set of
piece orders for the latter cosets. Let $R_j$ contain the orders confined
to fiber $j$. Translation and induction give at least
$$
\sum_j M(R\cup R_j)
= M(pR)+\sum_j\sum_{d\in D(R_j)\setminus D(R)}\varphi(d)
\ge M\left(pR\cup\bigcup_j R_j\right).
$$
The inequality uses $D(R)\subseteq D(pR)$. This proves precisely the
required estimate for arbitrary subfamilies.

Let $h_i=[G:H_iF]$ and $\ell_i=[F:H_i\cap F]$. Use
$d_i=h_i\ell_i$ from the subgroup product formula. The image $X_i$ is a
coset of index $h_i\mid r$ in $Q$. For $J=\{i:\ell_i>1\}$, write
$T=\bigcup_{i\in J}X_i$, $\nu=\sum_{i\in J}1/d_i$. A part outside $J$
takes whole fibers, so counting the full preimage of $T$ gives
$|T|=r\nu$.

For any two subgroups $H,K$, $[G:H\cap K]$ is a multiple of both
indices. Coprimality makes it at least their product. Counting the
$|H\cap K|$ representations of each element of $HK$ gives $HK=G$.
Thus $x^{-1}y\in HK$ and the left cosets intersect. This proves F1.
Within a fiber $yF$, a point $z$ of a part gives the piece
$z(H_i\cap F)$. Translation by $y^{-1}$ gives disjoint left cosets in
$F$, so their local indices too are pairwise non-coprime.

Represent integers supported on the finite prime set $P\supseteq\pi(n)$
by their valuation vectors. A set has weight $W$ equal to the sum of
reciprocals of its integers. Total weight is the finite geometric product
$\Pi_P=\prod_{p\in P}p/(p-1)$. Multiplication by $s$ divides weight
by $s$. A divisibility up-set is closed under such multiplication.
For finitely many heads the weight of their up-closure is $\Pi_P$ times
the density of their multiples, since every nonempty intersection is an
up-set of one least common multiple. Inclusion-exclusion proves the identity.
Sun therefore bounds each head up-closure by $\Pi_P/r$ times the size
of the corresponding image union.

Split local indices into a generic class and special classes as in
`CORES.md` 25 to 33. Use all heads from $J$ for the generic up-set $U$
and heads of class $k$ for $E_k\subseteq U$. For each class, multiply
its up-set by its shifts, chosen so every local index has a dividing shift.
Their union $K$ contains all $d_i$ for $i\in J$. If $J\ne\varnothing$
and indices are distinct, their weight is $\nu$, strictly less than
$W(K)$. Any one such index has arbitrarily large multiples in $K$
by a prime dividing it. This is indispensable at equality.

Suppose $W(K)\le c_0 W(U)+\sum_k c_k W(E_k)$ with nonnegative prices.
In each fiber choose one representative per special class present. Their
local indices are pairwise non-coprime. A bound $\gamma$ on the sum of
their prices gives total special image cost at most $\gamma|T|$, by
summing over fibers. Thus

$$
\nu<W(K)\le\Pi_P(c_0+\gamma)\nu.
$$
Every certificate with final factor at most one forces $J=\varnothing$.

### 2. Certificates for all up-sets and the mixed-prime reduction

For shifts on one up-set $E$, suppose the previous shifts have left a
remainder $V$ in $E$. The part of $sE$ still in $V$ lies in $sV$, since
any earlier shifted set is upward closed. Hence adding $s$ leaves at least
$(1-1/s)W(V)$. Iteration gives price $1-\prod_s(1-1/s)$, also for an
empty list. For a block of shifts with gcd $g$, factor $g$ out and divide
the resulting bound by $g$. Its union $X$ is upward closed and contained in
$gE$. For an earlier shift $t$, multiplication by $t/\gcd(g,t)$ maps $X$
into $X$ and into $tE$. This leaves an incremental fraction at most
$1-\gcd(g,t)/t$. The same is true for $tU$ generic, because $E\subseteq U$.
It need not hold for another special class whose up-set could be empty.
These facts give GP and X (`CORES.md` 51 to 70, `NONSOLVABLE.md` 46 to 81).
My recursion chooses the last block and minimizes the prefix separately.
Factoring a sole block decreases its entries when its gcd exceeds one.
All other recursive subproblems have fewer shifts. Every resulting bound
therefore has a finite derivation. Divisibility-minimal indices suffice for
S1, since the up-set already supplies every multiple.

For Lemma J, set $Y=bA\cup cB$ and take the generic shift $t$. Take
$e=t/\gcd(t,b,c)$ and $m=\mathrm{lcm}(b,c)$. Then $eY\subseteq Y\cap tU$.
The extra union thus costs at most $(1-1/e)W(Y)$. Also
$bA\cap cB\supseteq m(A\cap B)$. The overlap saves at least
$(1-1/e)W(A\cap B)/m$. For any $0\le\delta\le(1-1/e)/m$ this saves at
least $\delta(W(A)+W(B)-W(U))$, even if the expression is negative.
This gives exactly the trade of `NONSOLVABLE.md` 114 to 138.

For Theorem 6 the generic shifts are 10 and 15. Factoring 5 gives
$(1/5)(1-1/2\cdot2/3)=2/15$. Shifts 5 and 6 in separate classes cost
$1/10$ and $2/15$ after discount against 10. In the 6 class, indices
are prime to 5, so only the larger cost enters the budget. This gives
$4/15$ against $\Pi_{2,3,5}=15/4$. The equality case is real. For the
whole lattice, the shifts 6, 10 and 15 cover 8 residues modulo 30.
Six cosets of one index-6 subgroup in $A_5$ with $F=G$ have $\nu=1$
and distinct-vector weight $1/6$, illustrating why distinctness matters.

I reconstructed the split cases with three explicit patterns. The support
label is the product of the distinct prime factors, used for compatibility.
Each special label below has one shift. Every unassigned index must be
divisible by a generic shift. The checker tests those divisibilities for
every row. These are independent certificates under the submitted rules.

* For supports among $2,6,7,14,21,42$, use generic 14 and 24. Put support 2
  at shift 8, and 7 and 21 together at shift 7. The latter class has no
  even elements. Thus the price is
  $3/28+\max(1/12,1/14)=4/21$.
* For supports among $2,5,6,10,15,30$ including 2, use generic 10 and
  shifts 16, 5, 6, 15 respectively on 2, 5, 6, 15. Use J for 16 and 6
  with $e=5$ and $\delta=1/60$. Generic cost becomes $7/60$, with
  respective prices $2,6,7,2$ in sixtieths. Intersecting families cost at
  most $9/60$ more. In particular 2 meets 6 but misses 15.
* For supports among $3,5,6,10,15,30$, use generic 15 and shifts
  81, 5, 6, 10 on 3, 5, 6, 10 respectively. Their prices are
  $4/405,2/15,2/15,1/15$. The budget is at most $1/5$ beyond $1/15$.

The last two patterns attain the total price $4/15$ on the cases used.
The price after multiplication by the actual $\Pi_P$ is checked on each
pair. These patterns cover 90, 275 and 69 pairs respectively.

For the finite criterion put $\pi_r(D)=\sum_{g\in D}\varphi(r/g)/r$.
This is the probability that the gcd of a uniform residue with $r$ lies in
$D$. For up-sets this is the density of the union of the corresponding
multiples. Split the indices into $A$ for 5, $B$ for those prime to 5 and
$C$ for the remaining ones. This works even when the 6 divisibility
condition is absent. Use the same letters $A,B$ for the two head up-sets
inside the all-head up-set $U$ in the divisors of $r$. If $J$ is nonempty,
then $U$ is nonempty. The finite union of products
$\Lambda_A A\cup\Lambda_B B\cup\Lambda_C U$ has weight at least $\nu$.
Sun and disjointness of the $A,B$ image unions give
$$
\max(\pi_r(U),\pi_r(A)+\pi_r(B))\le\nu.
$$
Consequently Theorem 10 requires a **strict** ratio below one for every
allowed triple. No extra lattice point is guaranteed.

For Theorem 11 take $r=r_0m$ with $r_0$ the 2,3,5 part, and require the
core order to have no other primes. At each fixed divisor $b$ of $m$, the
head slices in the divisors of $r_0$ are up-sets and increase with $b$ in
divisibility order. Weight in a slice is divided by $b$. Measures $\pi_r$
split with probabilities $\rho(b)=\varphi(m/b)/m$. If the slice has linear
bound $L=c_U\pi(U_b)+c_A\pi(A_b)+c_B\pi(B_b)$ using $\pi=\pi_{r_0}$,
then $L$ is increasing. Also, $1/(b\rho(b))$ decreases as prime
exponents increase. Under the product distribution $\rho$ their expectation
of the product is at most the product of expectations. On one chain, average
the product of the two differences at two independent draws, which is
nonpositive. Condition on one coordinate and apply induction to the
remaining product. The conditional means have opposite monotonicity, so
the one-chain argument finishes the induction. This also covers $m=1$.
The second expectation is $\sigma(m)/m$. Summing gives the ratio bound
$$
(\sigma(m)/m)(c_U+\max(c_A,c_B)).
$$
The same argument with an up-set indicator proves H1. For the unused 9'
criterion, sum H1 separately over equal local indices with distinct heads,
weight by the reciprocal local index, then apply fiber compatibility.

I derived the slice prices even for cores missing from Lemma 12's table.
Use $S$ equal to the primes of $r_0$. Lift each up-set to all $S$-smooth
multiples, of weight $\Pi_S\pi_{r_0}$ by the identity above. Separate local
indices $ts$ by the fixed part $t$ prime to $S$, and keep minima of $s$
within each class and slice. Price generic shifts by GP, special ones by X
against generic shifts only, taking no discount if there are none. Divide
by $t$, sum by class and multiply by $\Pi_S$. This covers the original
finite shell, including $S=\varnothing$. For $A_5$ and $S=\{2,3\}$,
the $t=1$ special shift 6 costs $1/2$ after scaling. At $t=5$ the generic
shifts 2 and 3 cost $2/5$ after scaling and the special shift 1 adds
$3/10$. Hence the price is $9/10$ before the divisor factor. For core
$2160$ number 1 at $r=7$, $S$ is empty and the price before that factor
is $119/180$, giving $34/45$.

### 3. Exhausting the exceptional groups and the refined maximum

Every index is in
$L=(\operatorname{Div}(r)\cdot(\Lambda(F)\cup\{1\}))\setminus\{1\}$
for a nontrivial partition, by the product formula. Distinctness and
disjointness require a pairwise non-coprime subset with reciprocal sum one.
Since weights are positive, maximize over maximal intersecting support
families, including every available index on each selected support.
The search maintains possible and previously excluded neighbors of a
partial clique. A maximal extension must contain a chosen pivot or some
non-neighbor of it, even if the pivot was excluded. Branching on those
possibilities and moving processed vertices to the excluded set enumerates
all maximal families. The same procedure works for the class budget and
for maximizing densities, which also cannot decrease on adding indices.

For a normal subgroup $S$ of prime index $q$, if a part is $xS$ then all
other subgroups $K$ must lie in $S$. Otherwise $KS=G$ forces intersection.
Every other fiber is partitioned by cosets inside it. Translation yields
indices divided by $q$, still distinct. A single part there repeats $q$,
so there are at least two. This proves Iq, including I2.

The 21 early cases in `NONSOLVABLE20000.md` 61 to 83 consist of both
960 cores at $r=7,11,13,14,17,19$, six 1920 cores (all except number 4)
at 7, the 2160 core at 7, and cores 10080 and 14520 number 1 at 1.
I checked every listed rational value in `inspect_early`. For prime $r$
the checked automorphism and core orders are prime to $r$. A Sylow subgroup
of order $r$ thus centralizes $F$ and is a direct complement. Coprimality
recovers each component of any element by powers, so all subgroups split.
Alternatively the superset $L$ alone suffices for these bounds.

At $r=14$ the number of Sylow 7-subgroups of the quotient divides 2
and equals 1 modulo 7, so it is 1. Its order-7 subgroup has preimage
$G_0$, a direct product by the same argument. Any index-2 subgroup contains $F$
because the target quotient is abelian, hence equals $G_0$. Apply I2 and the
already closed $r=7$ case to forbid index 2. Including 2 would give
$2243/1680$. Deleting it gives $1403/1680$. At order 6720 the seven maximal
weights are exactly those on paper line 145, with maximum $571/840$.
For core 10080 number 1 the 56 indices have an all-even maximum
$2389/2520$. These calculations need no supposition about how the author
produced the indices.

The three remaining pairs have $s(L)$ equal to $1301/1260$, $1931/1260$,
$185/168$ in the order of `NONSOLVABLE40319.md` 102 to 104. All exceed one.
At $r=1$ GAP identifies core 20160 number 1 with $A_5\times SL(2,7)$.
For the other two let $F=A_5\times PSL(2,7)$, checked isomorphic to core
10080 number 1. Form $D=S_5\times PGL(2,7)$. Its derived group is the
required product (factor isomorphisms checked), and its centralizer in
$D$ is trivial. Thus conjugation embeds $D$ into the automorphism group
of $F$. Both sizes are 40320. The outer group is the product of the two
factor quotients of order 2.

For any such extension $C=C_G(F)$ meets $F$ trivially, so $|C|$ divides
the prime index. If nontrivial it is a direct complement. Otherwise
conjugation embeds $G$ into $D$ containing the inner group $F$. By the
subgroup correspondence it is the whole preimage of an order-$q$ subgroup
of $C_2\times C_2$. This yields exactly the two one-factor enlargements
and the diagonal for $q=2$, and none for $q=3$. No choice of lifts can
produce another extension. The four order-20160 extensions have distinct
subgroup class counts. Each constructed extension has derived group
isomorphic to $F$. A perfect group has no subgroup of index 2 through 4,
since a nontrivial transitive permutation image would be both perfect
and solvable. It follows that indices at most $q$ in $G$ arise from
$G/F$ and the only proper one is $q$, with subgroup $F$. Iq and the
10080 calculation exclude it.

For disjoint parts $HK\ne G$ is necessary. If $HK=G$, then $HgK=G$
for every $g$. Thus $H^aK^b=a^{-1}(Hab^{-1}K)b=G$ for independent
conjugates, and conversely by inversion of the conjugators. This justifies
one representative per conjugacy class. For unequal indices $d,e$, ban a
pair exactly when $de$ divides $n$ and $de|H\cap K|=n$. I used explicit
set intersection of the subgroup elements. Equal indices cannot both
be chosen. The exact maxima excluding the full group and, in extensions,
the single index-$q$ class were as follows.

| Group | All classes | Forbidden pairs at distinct eligible indices | Maximum |
| --- | ---: | ---: | ---: |
| $A_5\times SL(2,7)$ | 250 | 611 | 76/105 |
| $F\times C_2$ | 687 | 2122 | 83/105 |
| $S_5\times PSL(2,7)$ | 531 | 1598 | 81/112 |
| $A_5\times PGL(2,7)$ | 328 | 787 | 26/35 |
| Diagonal | 283 | 628 | 81/112 |
| $F\times C_3$ | 510 | 2124 | 71/84 |

The search branches on skipping the least remaining index or choosing
one eligible representative there. A representative can be discarded if
another at that index forbids a subset of its remaining conflicts. Every
extension of the discarded choice then works for the retained one with
the same weight. An upper bound adds one weight for each remaining
index regardless of conflicts. I checked the resulting winner against
all forbidden pairs. The direct-factor argument at paper line 187 also
works. Avoiding subgroups containing the first factor gives $629/840$,
and avoiding those containing the second gives $367/630$. A subgroup from
each family would have product the whole group.

## Exhaustive computation and reproduction

`util/referee/util/catalogue.g` calls `NumberPerfectGroups` at every positive
order through 40320, cross-checks `SizesPerfectGroups`, then takes every
identifier at orders 2 through 40319. The four workers partition positions
by their residues modulo 4. Order 1 occurs in the library but cannot be
the residual here. Each group is constructed as a permutation group and
checked for order, identifier and equality with its derived subgroup.
The 191 nontrivial cores include 90 above 20000. For 136 I obtained the
indices of representatives of all conjugacy classes of subgroups and
removed 1. For the 18 cores 21504 numbers 5 to 22 and the 37 cores 30720
numbers 1 to 37, I took all divisors divisible by a maximal-subgroup index.
Every proper subgroup lies in some maximal one, so no possible local index
is lost. A certificate on this larger set restricts to the actual indices,
regardless of whether a particular search heuristic is monotone.

In `cores.txt` the fields are core order, identifier, class count, maximal
indices and full proper indices. The 55 rows using supersets have class
count zero and a hyphen in place of the full list.
`util/referee/util/arithmetic.py` and `util/referee/util/census.py` loop over every
positive multiple of each core order from 1440 to 40319. Every possible
residual occurs among these pairs. Even the direct product with a cyclic
quotient realizes each pair. The 61 pairs below 1440 fall under
Theorem A. In `pairs.csv` each record gives order, core order, identifier,
quotient order, successful rule and a rational bound. This is the final
shell factor for S1, 6, 11 and split, the exact maximum ratio for 10,
the index bound for B and the worst refined bound across the possible
groups for B*. These bounds use the index sets just described.

| Interval | S1 | 6 | 11 | Split | B | 10 | B* | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1440 to 6719 | 117 | 42 | 98 | 48 | 0 | 3 | 0 | 308 |
| 6720 to 20000 | 289 | 55 | 324 | 158 | 20 | 10 | 0 | 856 |
| 20001 to 40319 | 452 | 48 | 545 | 228 | 56 | 39 | 3 | 1371 |

I used 11 on cores satisfying the condition of Theorem 6 with smooth core
order. Below 20001 I gave 11 priority over the early B table, and applied
10 after reserving its unresolved B entries. Above 20000 I used the order
in `NONSOLVABLE40319.md` 41 to 50. The sole overlap of Theorem B's 21
entries with the assigned preceding rules is the order 15120 case with
core 2160 number 1. The 79 cases counted under B or B* directly exclude a
nontrivial partition with distinct indices. All 2456 others force
universality. Applying Theorem A to their quotients proves Theorem 1.

The largest accepted bound was 1 for S1, 6 and split, with 92, 145 and
344 equalities respectively. For 11 the largest was $384/385$ at order
27720 with core 120. For 10 it was $3671/3780$ at order 30240 with cores
60 and 120. The B maximum was $637/660$ at order 31680 for both 960 cores.
The B* maximum was $71/84$. The proof uses no decimal cutoffs.

`util/referee/util/triples.cpp` enumerates the divisor up-sets in descending
divisor order. Each next element may be omitted, or included exactly when
all strict multiples have already been included. Every up-set has a unique
such history. For every nonempty $U$ it tries all ordered pairs of up-sets
contained in $U$, including empty sets and overlaps. The numerator is the
sum of $n/d$ over the union of products, counted once per bit. The
denominator is $f$ times the larger residue count, using gcds of every
residue modulo $r$. Cross multiplication gives the exact ratio. All targets
divide $n$, the largest set of head divisors tested has 24 members, and
the program rejects excess capacity at 64 head positions or above 192
target positions. A numerator is at most $192n$, a denominator at most
$2n$, and their product below $6.3\cdot10^{11}$ fits signed 64 bits. The
largest list had 887 up-sets. The 52 successful pairs required 195306405
triples, with the three B* pairs tested separately in the same run.
The latter attained $559/420,559/420,79/56$ in the order used above.
Python recalculates the returned maximizing triple's ratio by set unions
and direct residue divisibility. All other arithmetic uses exact Python
integers and fractions or GAP group calculations.

`util/referee/util/refined.g` builds the six groups and all the forbidden
pairs from scratch. `util/referee/util/refined.py` searches the resulting
graphs. No graph, index list or case verdict from an earlier run supplies
a premise. The retained mathematical tables are compared against the new
calculation. The comparison is supplementary to the inequalities.

## Strongest attack

I tried to break the passage from an index pair to **all** extensions at
orders 20160 and 30240. The unrefined test actually fails even after the
excluded classes are removed. Its maximum is $1301/1260$ in all five
order-20160 groups and $1159/1080$ in the order-30240 group. Thus one
missed extension or unjustified ban could matter. I checked the full
centralizer and automorphism argument, constructed the diagonal preimage
explicitly, and used element intersections and an index-by-index optimizer
allowing every subgroup class. In particular one may not choose an
arbitrary subgroup at each index. The proof above accounts for every
extension, and the exact maxima all fall below one. I found no
counterexample to Theorem 1 or failed essential inference.

Other attempts included using a prime outside 2,3,5 against the sharp shell
factor, testing the equality case in the finite criterion, putting index
2 back into the exceptional 13440 set, and dropping pair incompatibility.
The last three give genuine failures of the corresponding weakened checks.
The controls include a synthetic finite shell with $r=1$ and local indices
$2,3,6$ whose maximum ratio is exactly 1, and one above 1 with $2,3,4,6,12$.
On $r=6$ a separate brute-force subset search checks the up-set search.
The index optimizer is compared with direct subsets on three small inputs.
A synthetic graph has two choices at the same index with different bans.
Its maximum is $11/12$ and passing to the graph with no bans makes it
exceed 1. The controls also check rejection of a missing core, a truncated graph
stream, an absent maximal index and a new unsupported prime. I ran a
temporary copy accepting the equality case as strict in its control expectation.
It exited 1 under Python optimization. A deliberate GAP error with
`--quitonbreak` also exited 1. Exceptions and subprocess failures propagate
to the full command. No numerical approximation, statistical sampling or
iteration limit supplies a certificate.

## Defects and limits of the submitted text

These findings qualify the paper and notes. None is needed as a true
assertion to complete the derivation above.

1. **The obstruction count is false.** Paper line 72 says exactly 21
   pairs through 20000 are blocked by the lower bound. For any pairwise
   non-coprime set of local indices, put the whole lattice in its active
   classes and the generic class, and empty sets elsewhere. The shell
   contains all their multiples. This proves LB by the density identity.
   In particular $6,10,15$ give $4/15$. Core $A_5$ at order 2520 already
   has this obstruction with prime 7 but is closed by 10. Maximizing
   density by maximal support families, counting residues modulo the
   least common multiple, gives 11 blocked pairs below 1440, 101 in
   1440 to 6719, and 354 in 6720 to 20000. Thus there are 466 through
   20000, or 455 in the two census intervals. All those indices came
   from full subgroup lists. The number 21 counts a selected index-test table.
   It understates the number of LB obstructions. The stated lower bounds $23/70$ for
   core 10080 number 1 and $4/15$ for 14520 number 1 do hold.
2. **The automorphism assertion is overbroad.** Paper line 110 fails at
   the two $r=1$ entries. The automorphism group orders are 40320 for
   10080 number 1 and 72600 for 14520 number 1, divisible by 7 and 11
   respectively. Restrict that claim to the cores needing a coprime
   complement. The printed proof separately uses $G=F$ at $r=1$.
   The header of the last B row also needs its restriction to the indicated
   set without index 2. The computed value is for that set.
3. **Some general statements need qualification.** In `CORES.md` lines
   35 and 176, for $A_5$ the minima are 5 and 6. Their GP is exactly
   $1/3$ by the two-shift bound and full lattice, giving $5/4$ after
   scaling. The reported 1 is incorrect. S2 still gives nothing for this core. The Frattini
   quotient in line 41 requires normal $N$. For example in the upper
   unitriangular group of degree 4 over the field of five elements,
   $N=\langle I+E_{13}\rangle$ is in the derived group by the elementary
   commutator of positions 12 and 23, hence in the Frattini subgroup
   since maximal subgroups of a finite prime-power group have prime
   index and are normal. Conjugating by $I+E_{34}$ adds a nonzero entry
   in position 14. Central subgroups are normal and the elementary
   maximal-subgroup argument at line 155 works. I did not rely on any
   cover transfer or on Gaschütz.
4. **The mixed constants need care.** In `MIXED.md` line 119 the density
   equality requires an up-set. For $r_0=2$, $X=\{1\}$ has mass $1/2$
   but density 1. All applications use up-sets. Line 123 needs an empty
   generic slice to have zero discount, as in the worked example. The
   table gives total prices, so the independent derivation above provides
   the individual coefficients and the unlisted cores. I checked all
   24 total prices for the three tabulated groups, including the
   full-prime row. For the lower bounds, take $U$ full and one special
   class full, the other empty. As the exponents increase, each slice
   exhausts its smooth multiples. The larger of the two limits, computed
   by residue densities times the geometric factor and divided by the
   outside parts, equals the listed price. For nonempty $S$ any nonempty
   finite shell omits some lifted multiple. There are finitely many
   triples at fixed $r_0$, so a strict slack for every nonempty $U$
   permits scaling down the linear prices. But “no finite $r_0$ attains
   it” in line 125 is false for $S=\varnothing$. At $r_0=1$ the full
   configuration already gives the listed price, for instance $31/60$
   for $A_5$. No optimality assertion enters Theorem 1.
5. **The next order is separate.** I checked the six indicated pairs at
   40320 through the unrefined tests and the stated 5 versus prime-to-5
   split. The same screens also fail for core 1920 number 1 at $r=21$,
   with $s(L)=68/63$ and finite ratio $5203/5040$. Thus the line 223 count
   cannot be read as an exhaustive count for those screens. I did not
   determine the status under all possible refined tests at that order.
   There is no conclusion here about groups of order 40320.
6. **Scope of repair.** The reduction lemma uses the non-solvability
   assumption of its surrounding section. Read in isolation, its order
   argument would fail for a solvable group with trivial residual. The
   wrong F1 locator and the containment wording were addressed above.
   The short paper omits the local price and census details. I verified
   the argument using the accompanying mathematical notes and independently
   supplied the split certificates, missing slice data and searches. I
   cannot certify the author's software, the number of methods used to
   compute a lattice, or the formal and historical claims. I did not
   verify unused examples, broad cover lists or literature priority.
   No unprovided computation or theorem from those remarks is an
   assumption of this proof.

## Checklist

1. **Quantifiers and scope, pass for Theorem 1.** Every finite order up
   to the endpoint is covered. No exceptional set, density qualification
   or eventual claim occurs. The one-part case is deliberately excluded.
2. **Circularity, pass.** Derived series, induction on smaller group
   order, GP and finite searches all terminate by explicit decreases.
   The smaller groups in Iq are handled first. No target-equivalent
   theorem is assumed.
3. **Model and convention changes, pass.** The projection, fiber and
   subgroup-class transfers are proved above. Supersets only relax
   necessary conditions. There is no assertion that a feasible abstract
   family is realized or that a converging model yields a partition.
4. **Finite and statistical overreach, pass for the target.** This is
   finite coverage of the full stated range. Product probabilities are
   exact finite counts. There is no inference from sampling or agreement
   between correlated runs.
5. **Uniformity, pass.** The up-set bounds hold for arbitrary indicated
   sets. Prime sets and constants are specified per pair. Summations
   over exponent lattices have finite geometric total. No tested family
   is extrapolated to infinitely many groups.
6. **Extremal conclusions, pass for the bounds used.** Exact reciprocal
   sums and ratios are maximized in their own units. Positivity justifies
   maximal support families. The unused empty-prime nonattainment claim
   fails as shown above.
7. **Consequences and composition, pass for Theorem 1.** All inventory,
   solvability, order and exclusion hypotheses have been checked.
   Ancillary statements about obstruction counts and automorphisms fail.
   The proof uses the narrower facts checked above.
8. **Computation, pass.** Exact input generation, arithmetic, coverage,
   pruning and failing inputs are described above. No certified brackets
   or periodic windows are involved. Resource or capacity exhaustion
   cannot return a certified answer.
9. **Reproduction, pass for the independent check.** I ran the full
   command in the report directory and observed the counts, maxima and
   successful comparisons reported above. Each full run regenerates GAP
   data, builds the finite search and performs the optimizations. No
   author's rerun or cached success is claimed.
10. **Source and verdict fidelity, pass for the consumed results.**
    The F1 citation mismatch, scope of Menon's lemmas and unverified
    Lean claims are explicit. No earlier verdict or verifier quotation
    was supplied or used. This record gives a mathematical verdict only.

## Verdict and grading

**refutation-failed** for Theorem 1. The assertion follows under the
literature and catalogue reliance stated above. The submitted mathematical
route survives with the supplied notes and the explicit reconstructions
here. The false ancillary claims should be corrected. I found no
load-bearing need for those claims or for Menon's main result.

This report does not certify formal verification or the stronger claims
outside the order range. A distinct fresh grader must assess the report
and independence in `grade.md`. I assign no grade or tier.
