---
name: problems/group_theory/E1160/claims/evidence/verify/whole_claim/report
title: "Problem 1160 · Review of the whole argument in version 5"
desc: |
  Review for Problem 1160. Heugh v5 gives the weak comparison for every
  exponent. The proof uses external theorem statements and published group
  catalogues.
created: 2026-12-22T04:26:23Z
updated: 2026-12-22T04:26:23Z
---

# Problem 1160 · Review of the whole argument in version 5

***

## Subject and independence

I was the independent mathematical reviewer (GPT-6), charged to refute the
full assertion. I examined the frozen extraction on 2026-12-22 UTC. The freeze
was 2026-12-22 03:36:08 UTC from the 03:23:20 UTC revision. The statement and
conventions are in `subject.md`, reproducing the Statement of
`wiki/problems/group_theory/E1160/_index.md` and the claim and scope of
`wiki/problems/group_theory/E1160/claims/2026_12_06_heugh.md`. The target is
the full weak inequality for isomorphism types, all positive integral orders
and every nonnegative integral exponent. The proof is Aydin Heugh, *A
computer-assisted proof of Erdős Problem 1160*, v5, DOI
10.5281/zenodo.24912759, theorem on p. 3.

I worked in a fresh, separately commissioned context. I had no part in
constructing this proof, its certificates, the extraction or any prior
assessment. I read only the assigned packet and my own checks. I saw no prior
verdict, private advocacy, excluded discussion, other review or outside search
results. I read the frozen files in place and left their contents unchanged.
My additions are this report and the three check files beside it.

I read `docs/verification.md`, `subject.md`, the source list and supplementary
readings, the mathematical argument and references on the images of pp. 2–23
under the stated cuts, with layout text used as a search aid. I inspected all
17 `certificates/*.py` files and `catalogue.g` from the supplement as inert
text. I checked the output tables in the supplement against recalculation,
including all prime rows' final bounds, using selected lines for detailed
inspection. I did not audit every display field or progress message. I read
the print excerpts, HTML extracts, catalogue documentation, relevant source
definitions and entries specified below, processing the repetitive group lists
as data. I did not run supplied code, follow external links, inspect a live
repository or do a build.

The mathematical reconstruction follows below. With the supplied input layout
my independent checks rerun with standard-library Python 3, assertions
enabled.

```sh
nice -n 19 python3 -I -B inventory.py
nice -n 19 python3 -I -B bounds.py
nice -n 19 python3 -I -B cofactors.py early bridge 5 7 11 13 9 15
```

I ran these commands successfully. The first uses the raw local list data and
rank intervals with transcribed source rules. The last uses
`supplement/arithmetic-replay.txt` only for comparisons after calculating the
bounds independently. None of the three imports supplied code.

## Restatement

Fix any integer $m\ge0$. For every positive integer $n\le 2^m$, the number of
finite groups of order $n$ up to abstract group isomorphism is at most the
corresponding number at order $2^m$. Every count is finite by the finite
number of multiplication tables. That endpoint is in the domain, so the
asserted maximum and the requested inequality are equivalent. If the question
admits $n=0$, there is no group of that order and $g(0)=0$ works. The case
$m=0$ has just the trivial group at the positive endpoint. There is no
uniqueness or strictness claim.

## Checklist

1. **Quantifiers and scope — survives.** Every order is covered by the
   disjoint odd-part reduction and the overlapping cutoffs recorded below.
   There is no almost-all exception, limit claim or density argument. I
   included the equality orders, 1024, the three exceptional powers of 3, odd
   orders and both sides of the finite joins.
2. **Circularity — survives.** Cancellation follows from finite homomorphism
   counts independently of the theorem. The extension inductions descend by
   strictly smaller kernels, dimension or order. Growth of the binary counts
   is established using a fresh endpoint construction. No part assumes
   eventual dominance.
3. **Model and convention changes — survives.** Class-two spaces give actual
   groups for the lower bound. Presentations, marked groups, split actions,
   restrictions and summand choices overcount sources only in the allowed
   direction. I checked the transfer to unmarked isomorphism classes and the
   possible repeated kernels. No convergence or classification by syntactic
   similarity is used.
4. **Finite and statistical overreach — survives.** The finite tests end at
   specified cutoffs. The rectangles are enclosures over real boxes and the
   forward-difference tests are polynomial identities. The random-vector
   argument is an exact finite expectation. No independence of different
   experiments or statistical extrapolation is needed.
5. **Uniformity — survives.** The odd width, binary exponent and rank
   dependence remain in the bounds until eliminated by explicit inequalities.
   The two continuous checks control every allowed inverse exponent. The
   high-rank and polynomial arguments cover the rest without an interchange of
   infinite sums.
6. **Extremal conclusions — survives.** I recalculated interval maxima in
   numbers of isomorphism types and compared endpoint lower counts in the same
   units. The endpoint itself supplies attainment. I also checked the rank and
   quotient maxima, and tested the relative charges as fractions of the
   endpoint.
7. **Consequences and composition — survives.** I checked each proposition and
   the uses of Appendices A–E, in particular the normalization, rank jumps,
   simple-factor restrictions, inventory bounds and costs of all labels. The
   three rederivations and subsequent checks explain how the local
   consequences combine. No independent premise about a tested sample
   substitutes for catalogue completeness.
8. **Computation — survives.** Integers, exact fractions, outward rounding and
   integer square roots suffice. A missing order, overlapping list, incorrect
   rank endpoint, wrong Sylow conjugacy count, negative margin, unclosed
   rectangle or overspent endpoint fails an assertion. The box check raises on
   depth exhaustion. As a direct boundary test, $t=1$ has $r=2$ and $D(r)=3$,
   and for $t=2$ it jumps to 3. The finite marked check searches for $r$
   directly and the small-cofactor check validates the root formula.
   Period-dependent windows do not arise.
9. **Reproduction — survives for the mathematical checks.** The commands above
   recompute every required comparison and exit nonzero on assertion failure.
   They do not certify cached success. I read the supplied driver and its
   coverage, and did not test operation of the author's original CLI, GAP
   installation, or replay commands verbatim. Supplied code is inert under the
   commission. No execution claim about that environment is needed.
10. **Source and verdict fidelity — survives.** The exact theorem implies the
    Statement including the harmless zero extension. I distinguish primary
    statements, secondary restatements, library scope and my calculations
    below. There was no earlier verifier's ruling in scope. I make no claim of
    external acceptance or formal verification.

## Weakest steps

### 1. Endpoint credit and the discount for a fixed Sylow group (pp. 3–4, 17–19)

Write $D(d)=d(d+1)/2,\ J(d)=d(d-1)/2$. A central split line has a character
nonzero on the kernel. More generally a functional on a central elementary
kernel gives a split pushout exactly when it extends to such a character. Thus
an injective space of classes puts the entire kernel in the Frattini subgroup.
For elementary abelian base the latter is exactly the kernel. Changing its
basis forgets only the choice of injection onto the space, and changing the
base acts by the linear group. The distinct-rank orbit ceilings therefore add.
Counting independent tuples gives the Gaussian products. The first two factors
of the binary denominator product times $1-\sum_{i\ge3}2^{-i}$ give $9/32$,
sufficient for both inequalities. The exponent $Q(m)=2m^2(m-6)/27$ follows at
$d=\lfloor2m/3\rfloor$ with residuals $0,k-17/27,2k/3+5/27$ for
$m=3k,3k+1,3k+2$, $k\ge1$.

For a fixed base $P$ of rank $d$, a class on its top that becomes split on $P$
comes from pushing the defining extension out by an invariant character of
$\Phi(P)$. Indeed a splitting is a lift of the quotient map, and restricting
the lift gives that character. Two such characters differ by a restriction
from $P$, hence here agree. This removes exactly $t=\dim\Phi(P)/P_3$
dimensions. Automorphisms act on the inflated image through $\Gamma_P$.
Inequivalent planes under that image give distinct pairs of group and kernel.
If there are $z$ dimensions of central involutions in the base Frattini
subgroup, the corresponding space upstairs has dimension at most $z+c$, by
projecting to the base. Dividing one pair's contribution by the number of
actual possible planes upstairs gives at least

$$
m_c(P)\ \ge\ [D(d)-t;c]/\bigl(|\Gamma_P|[z+c;c]\bigr).
$$

For each endpoint group the pairs are orbits of subgroups. Summing their
reciprocally weighted contributions uses at most one unit, including all
quotient types. Rank is preserved. This proves both the global and the
rank-specific budgets.

For the opposite count fix $\phi:P\to S$ onto with kernel $K$. The outer
action of $H$ on $K$ together with this epimorphism fixes the restriction
extension. For two candidates correct section lifts to act identically on $K$.
The factor sets then differ by a central 2-cocycle and its class vanishes on
$S$, hence vanishes by odd index. Thus relabeling $P$ may safely identify
data. This does **not** by itself justify dividing by all of $\Gamma_P$.

Here is the orbit calculation. Put $V=K/\Phi K,\ g=\dim V_S,\ e_K=\dim V$.
Coinvariant generators generate over $S$, since any nonzero leftover quotient
would have a nonzero invariant dual vector by the orbit count. The induced
module is a quotient of $g$ regular modules, hence on $S$ has coinvariant
dimension at most $qg$. Each desired extension module is a summand by summing
the counit section over cosets (odd index), with at most $g$ indecomposables.
Label the individual copies. Weighting the binomial sum by $q^{-i}$ gives at
most $(\exp(1)q)^g$ choices, including one at $g=0$. All literal realizations
of a given type with this restriction are conjugate by
$C=C_{\mathrm{GL}(V)}(S)$, of size at most $2^{ge_K}$.

The stabilizer of $\phi$ has image of size at least $|\Gamma_P|/n_\phi$ on the
top of $P$, where $n_\phi$ is the orbit size. Its kernel on $V$ acts there by
shears, fixing both the $d-t_S$ dimensional kernel and the $t_S$ dimensional
quotient, $t_S=d(S)$. Thus its image in $C$ has size at least
$|\Gamma_P|/(n_\phi 2^{t_S(d-t_S)})$. Its orbits in any transitive $C$-set
number at most the subgroup index even with nontrivial stabilizers.

For the lifts, $K_{i+1}=K_i^2[K_i,K]$ descends by the invariant-dual argument.
The inclusion $[K_r,K_s]\le K_{r+s}$ follows inductively by squaring and the
commutator identity for three normal subgroups. For the latter, modulo
$[ [A,B],C][ [A,C],B]$, conjugating $a$ successively by $b,c$ in either order
gives the same result, since the two correction factors commute with the other
subgroup and each other. Hence $[B,C]$ centralizes $A$. Changing generators by
deeper terms now shows automorphisms trivial on $V$ fix each graded layer. The
depth-$i$ differences are additive maps into $L_i=K_{i+1}/K_{i+2}$ by
centrality, with composition becoming addition. Take the subspace $B_i$ they
realize and quotient out the inner image $W_i$.

A lift difference vanishing on $S$ is a cocycle constant on right-multiplied
cosets $hS$. Summing over those cosets gives a coboundary with parameter fixed
by $S$. The invariant quotient dimension is bounded by
$g\dim L_i+(t_S-1)\dim W_i$. Indeed lifting an invariant class to $B_i$ gives
a cocycle in $W_i$ modulo coboundaries. Its $t_S$ generator values cost
$t_S\dim W_i$, subtracting coboundaries cancels the invariant correction from
$B_i^S/W_i^S$. Summing with the positive part of $t_S-1$, using
$\sum\dim W_i=\log_2|\mathrm{Inn}(K)|$, and $\sum n_\phi\le2^{jd}$ yields
Appendix B. The invariant-character argument above now has a restriction image
of dimension $d-t_S$, hence $g\le d-t_S+h^2_2(S)$. The center bound and
Appendix A give exactly the $X-\gamma_P$ bound of §4, including $K=1$ and
$S=1$.

### 2. Detecting dimensions and marked central lifts (pp. 15–17, 5–6)

I checked the degree-two bounds directly via central extensions. For
elementary abelian base of rank $r$ record lifted powers and pair commutators.
They determine the extension by collection. They can all be prescribed using
the bilinear cross terms of a factor set and the carry in each cyclic
coordinate. This gives $D(r)$, quadratic forms for $p=2$, and alternating plus
linear data for odd $p$. For a central Frattini line in a general base, record
a lift's $p$-power and its commutators with generators (at most $1+d$
dimensions). If zero, quotient by the lifted line to get inflation. Its kernel
costs one dimension by the invariant-character argument. The net increase is
at most $d$.

For a group with elementary central Frattini space $W$ of dimension $\mu$, in
a further central line extension the lifts of $W$ commute. Their commutators
with the group are central and therefore kill squares and commutators. Record
$\mu$ squares. Compare two classes with the same squares by subtraction, so
$W$ now lifts split. The cross commutators give linear forms $\ell_i$ on the
top, one per lifted basis vector of $W$. With these zero we are in the
inflation image, of dimension $D(r)-\mu$. To bound the cross terms write the
original factor set as bilinear forms $f_i(v,v')$ in ordered coordinates. In
the lifted product there is an extra scalar 2-cochain and a cross term from
commuting the lifted $W$ past a lifted top element. Associativity makes
$\sum_i f_i(v,v')\ell_i(v'')$ a coboundary, up to the choice of side. Summing
a normalized coboundary over the distinct permutations of any three basis
vectors gives zero in characteristic two. The two outer terms cancel in pairs
by cyclic order and the terms adding adjacent arguments cancel by exchange or
have a zero argument. This includes repetitions. These sums are precisely the
coefficients of the **formal** cubic $\sum_i f_i(x,x)\ell_i(x)$. Thus the
formal multiplication-kernel bound really applies, even over the two-element
field. Distinct quadratic pivots have $r$ multiples each, pairwise overlap at
most one and multiplicity at most three. This gives kernel dimension at most
$\min(J(\mu),\lfloor2r\mu/3\rfloor)=\kappa(r,\mu)$, and total at most
$D(r)+\kappa$.

A detecting subspace of dimension $s$ has preimage $U$ with
$\Phi(U)P_3=\Phi(P)$. In the quotient by $\Phi(U)$, a nonzero remaining second
term would equal its own squares times commutators with the ambient group,
impossible by the fixed-dual argument. Thus $U$ has rank $s$. Restrict a
central class to $U$. If split there, conjugation of a chosen splitting gives
a discrepancy cocycle on $P/U$ in $\mathrm{Hom}(U,\mathbb F_2)$, with trivial
action because $[U,P]\le\Phi(U)$. This costs at most $s(d-s)$ dimensions. With
zero discrepancy the section is normal and the class inflated from $P/U$, at
cost $D(d-s)$. Adding the previous bounds through the third term gives
$D(d)+\kappa(s,\mu)+s\ell$, bounded by $D(d)+\min(di,J(i))$ at depth
$i=\mu+\ell$.

The root space determines the marked group by collection. Quotienting a line
in the third term leaves that root and its least detecting dimension
unchanged. The lift cost is $\ell(D(d)+\kappa)+sJ(\ell)$. For the polar
saving, a high-rank quadratic is isotropic on a random vector with probability
at most $(1+2^{-r})/2$ by splitting symplectic pairs. A radical vector costs
probability at most $2^{-2r}$. A nonradical isotropic vector restricts all
other draws to its perpendicular, costing $2^{1-r}$, and leaves uniform draws
on a quotient of polar rank at least $2r-2$. Thus
$2^{D(r)}p_r\le(9/4)\exp(1/2)<4$ for $r\ge2$ and the first step costs at most
$3/2$. At $D(r)\ge\mu+2$ the expected number of surviving high-rank nonzero
forms is strictly below one. The kernel of restriction to the sampled span has
dimension at least $s-r$ since one can kill at least one dimension per
additional vector. A sample with no such high forms therefore yields $(s-r)_+$
independent low forms. Choosing the support of each polar form and then the
refinement gives the saving

$$
(s-r)_+[J(d-2r+2)-\mu-2]_+
$$

when $2(r-1)\le d$, and zero otherwise. This agrees with Appendix A.
Multiplying by the root and lift counts gives the marked exponent. Division by
$|\mathrm{GL}_d(2)|$ sums $1/|\Gamma_P|$, since each group has exactly the
index many inequivalent markings.

### 3. Small quotients without running the library's selection code (pp. 21–22)

For a soluble quotient $H$ with trivial 2-core its Fitting group $F$ is odd,
nontrivial here and self-centralizing in the sense $C_H(F)\le F$. The Sylow
2-group embeds on the product of the Frattini tops of the odd Sylows of $F$.
Indeed the automorphism kernels there have odd order. For each odd $n\le63$ I
used every prime exponent $e$ in $n$ in
$\prod_{p^e\parallel n}\prod_{i=1}^e(p^i-1)$. Smaller ranks are covered
because their product order is itself in range. The largest 2-parts up to 31
and 63 are 32 and 64.

In the nonsoluble case $H/R$ has just one simple socle factor since $15^2>63$.
The simple order is at most $32\cdot63=2016$, by the simple bound and
integrality of the 2-power. The six types in the source audit below leave just
the first four by odd part, with automorphism 2-parts $8,16,32,8$. The
radical's odd part is at most four. Its 2-core is characteristic and thus
trivial, so a nontrivial radical has Fitting group $C_3$, with 2-part of the
radical at most two. For $q\le31$ the radical vanishes. The possible
nonsoluble types there are $A_5,S_5$ at 15 and $L_2(7),\mathrm{Aut}(L_2(7))$
at 21. Here conjugation by $S_5$ on $A_5$ is faithful because a permutation
commuting with all 3-cycles preserves every triple and hence every point. Its
order already equals the automorphism order. The first pair has Sylows
$V_4,D_8$. The second has ranks at most three since the order-16 Sylow
contains a nonabelian subgroup of order eight (the upper unitriangular group
in $L_3(2)$). Each almost simple group here has trivial 2-core.

For the soluble cases at the ten specified odd parts, if $|F|=q$, then
$H=F\rtimes S$ for a faithful 2-subgroup of $\mathrm{Aut}(F)$, up to
conjugacy. Conversely such an action gives trivial 2-core, since a normal
2-subgroup centralizes $F$ and inner automorphisms of $F$ have odd order. A
projection of automorphism groups with odd kernel preserves the 2-subgroup
class count. In each preimage over a 2-subgroup the lifts are Sylows and
conjugate. For proper $F$, the embedding $H/F\hookrightarrow\mathrm{Out}(F)$
leaves only these cases.

* At 21, $F=C_7$ gives image $C_3$ or $C_6$, each with a unique split type.
  The other proper cyclic candidates at 9, 15, 21 and 25 exclude the remaining
  odd factor by their automorphism orders.
* At 27, $C_3$ is too small, and $C_9$ would force a normal 3-subgroup in the
  quotient, enlarging the normal 3-subgroup upstairs. For $F=C_3^2$ the image
  in $\mathrm{GL}_2(3)$ has nonnormal Sylow 3-subgroup. Two distinct
  transvection subgroups have distinct fixed lines. In their basis they
  generate $\mathrm{SL}_2(3)$ by row operations. There are precisely the
  special and full linear possibilities. Both have trivial 3-core and contain
  central $-I$. Conjugation by a lift of $-I$ induces identity on the quotient
  and negation on $F$, so the extension class equals its negative and
  vanishes. Both split types therefore occur, with no 2-core by faithfulness.
  Their 2-ranks in the generator sense are at most three, since a Sylow of
  order 16 in the full linear group contains an element of order eight.

For cyclic odd prime powers the automorphism 2-part is cyclic (reduction to
the prime has odd kernel). For $C_{15},C_{21}$ it is $C_2\times C_4,V_4$,
respectively. At 27 the five possibilities are cyclic, $C_9\times C_3$,
elementary, and the two nonabelian groups of exponent 3 and 9. One can see the
last two by lifting a basis modulo the order-three center, with commutator
generating it and cube map zero or a nonzero functional. In the mixed abelian
case the top preserves the order-three line and both diagonal signs occur,
with odd kernel to the diagonal. In the nonabelian cases the action on the
center is determinant on the top. At exponent 3 every basis change lifts by
the collected relations. At exponent 9 the nonzero cube functional transforms
by determinant, forcing one diagonal 1 in a basis adapted to its kernel. Both
signs for the other diagonal lift by those same relations. The two respective
2-subgroup counts thus come from $\mathrm{GL}_2(3)$ and $C_2$.

In `inventory.py` I enumerated all subgroups of explicit Sylows on vectors in
the three remaining full linear groups by adjoining one element until closure.
For $p=3$ I used multiplication by $1+i$ and Frobenius in $i^2=-1$ with an
additional sign in dimension three. For $p=5$ I used diagonal fourth roots and
coordinate exchange. Their orders match the 2-parts. I fused under the
**full** linear group by conjugating with elementary matrices and a
determinant generator. Squares generate the Frattini subgroup for a 2-group
since the exponent-two quotient is abelian. The resulting numbers of conjugacy
classes of 2-subgroups including the trivial subgroup in
$\mathrm{GL}_2(3),\mathrm{GL}_2(5),\mathrm{GL}_3(3)$ are $9,17,26$. All ranks
are at most three.

This gives $5,2,5+2+2,2,3+17,2+5+26+9+2+2,3,2$ at odd parts 17 through 31. For
9 and 15, in the column order $(0,0),(1,1),(2,1),(2,2),(3,1),(3,2),(4,2)$ the
soluble rows are $2,3,1,1,1,2,1$ and $1,3,2,1,0,1,0$. The soluble Hall group
is abelian and equals its centralizer. An element of order at least half the
Sylow order exists in each case by enumeration for $\mathrm{GL}_2(3)$,
directly for subgroups of $C_2\times C_4$, and for the two nonsoluble cases at
15. A rank-two Sylow therefore has a cyclic normal subgroup of index two. Its
generator order, conjugation and outside generator square give a presentation
by collection. Recording relator values in a central line extension determines
it for fixed lifts, hence $h^2_2(S)\le3$. The cyclic and trivial bounds are 1
and 0.

## Strongest attack

I tried to break the passage from a count of actions on a marked vector space
to a count over an unmarked Sylow group. A large group of automorphisms fixing
an action could invalidate a free-orbit division. Also different central
kernels can give the same endpoint, and a relative test paying only part of a
rank cannot then discard the entire rank. The stabilizer-index argument in
step 1 handles the first issue without assuming that realizations have trivial
stabilizer. The reciprocal weight is per actual subgroup plane and summed over
orbits, which handles the second. For the third I recomputed the first unpaid
layer from the inequality itself. For prescribed marked cost $S$, width $v$
and reserve $2^{-b}$, relative payment follows when

$$
v(D(d)-\mu-v-w)\ \ge\ \lceil\log_2(|\mathrm{GL}_d(2)|S)\rceil+b+2.
$$

The positive right side forces availability of the planes. I retained every
unpaid layer, or charged a whole rank. The ternary sign comparison uses
**strict** unpaid inequalities before rounding. I found no loss of coverage.
The closest early ternary use occurs at $a=15$, below $97/100$ but above
$96/100$. The bridge has zero slack in its rounded test at $a=209$, where
equality is sufficient. I also tested whether extra quotient types could
invalidate the relative widths by deriving the inventory independently in step
3.

## Remaining deductions and numerical coverage

### Reduction, labels and initial interval (pp. 2–5, 19–21)

Cancellation needs only
$|\mathrm{Hom}(X,P\times C_2)|=|\mathrm{Hom}(X,P)|\,|\mathrm{Hom}(X,C_2)|$.
Divide and induct on $|X|$, subtracting maps with each nontrivial kernel via
injections from the quotient. Equal homomorphism counts give equal injection
counts, so cancellation holds. Thus $b(a)$ is nondecreasing. For $q>1$ odd the
least endpoint is $m=a+c$, $c=\lceil\log_2 q\rceil$. This covers every larger
endpoint once the least one is proved.

A radical-free group has a direct product of nonabelian simple groups as
socle. Indeed distinct minimal normal groups commute, and a minimal normal
group is generated by the conjugates of a minimal normal subgroup of itself.
Distinct such conjugates commute and are nonabelian and centerless here, so
the product is direct with simple factors. The centralizer is normal and
disjoint from the socle, hence trivial. The group is therefore a subgroup of
its socle's automorphism group containing the inner group. With $t$ factors,
each costs at least two binary atoms and odd part 15. Distribute odd atoms
among labeled factors and a remainder. Each factor's binary exponent is below
$c$, with at most two types per order. Permutations and individual outer
orders cost at most $t!\prod\log_2|S_i|\le(2c)^t$ by the sum bound and
arithmetic-geometric mean. A group of size $\le 2^B$ has at most
$2^{l(B+1-l)}$ subgroups of orders in $[2^l,2^{l+1})$ by counting generating
tuples of length $l$. Each step while proper has at least half the subgroup
available and at least doubles the generated order. The sum after completing
the square has residual factor at most four by two integer points per unit
distance strip. This yields Seed including the count of factors. No nontrivial
seed can have order below 60, 2-part below four or fewer than two odd primes.

In the soluble radical chief layers are elementary abelian irreducible
modules. Over the preimage of a Sylow at prime $p$, rank jump $x$ means the
intersection with the Frattini subgroup has dimension $e-x$. Modulo it the
kernel is central and admits a retraction via the top, so restriction of the
extension class comes from that intersection. Its flag of trivial factors
gives cost $(e-x)h_p^2(P)$ base $p$. The possible intersections cost
$[e;x]_p\le p^{2x(e-x)}$, including the line case $p+1\le p^2$. When $0<x<e$
the preceding rank is positive and the increase in $D$ is at least $2x$. This
pays for the intersections at the occupied depths, which are disjoint. Seed
depths can be skipped. Each fixed label fixes the final ranks. Odd depth cost
is at most $v\lfloor v^2/4\rfloor/2$ in base $p$.

Any irreducible has a fixed vector for a Sylow $p$-subgroup and is a quotient
of its coset module, giving at most $\lfloor |H|_{p'}/e\rfloor$ types. In
characteristic two dimension one has just one. Killing the normal closure of
the other prime-power elements whose primes miss $\mathrm{GL}_e(p)$ is
legitimate for every such module. Each remaining earlier prime $r\ne p$ has
$r<p^e$, so the per-pair charge is bounded by the smaller log. The extension
cubic coefficient $1/(8\log_2^2 3)<1/20$ follows from $3^{12}>2^{19}$.
Expanding the cube leaves at least $Zxy/10$ credit per unlike odd pair. At
$c\ge9$, $Z>8,x>3/2,y>9/4$ give at least $x+1$, including an order bit. At
smaller widths the direct multinomial checks yield the four slacks
$47/32,177/40,22/5,271/160$. Binary insertions, cuts and rank jumps give the
other terms of $V$.

`bounds.py` sieves factors and constructs label totals in increasing order
from the possible final prime powers. It compares integer counts to exact
Gaussian orbit ceilings. The catalogue interval maxima for $m=2,\ldots,11$ are
$1,2,5,15,52,231,1543,20169,1090235,408641062$, first at
$3,6,12,24,48,96,192,384,768,1536$. The last two endpoints have
$E(10)=48675385828,\ E(11)=1773495872887972$. Order 1024 is a binary equality.
Of $2001\le n<2^{18}$, 56 have odd part below 17, 260084 pass the chief test,
and exactly $3^7,3^8,3^{10}$ need the first-line improvement. At each rank
$d<v$, alternating rank is the only alternating-form invariant by symplectic
elimination, giving at most $(1+\lfloor d/2\rfloor)3^d$ first choices. The
later exponent is $(v-d-1)D(d)+dJ(v-d)$. Adding the elementary group passes
all three.

### All odd parts at least 17 (pp. 5–7)

Odd orders at widths 19 and 20 give $10709/32,13211/32$ as upper exponents
from the factorial bound and the convex maximum at multiplicity 0 or $u$.
These are below 356 and 419. At 21 check $V(0,21)$ directly, then $u\le2c/3$
and the positive increasing quadratic $13c^2/540-4c/9-4/3$ suffice.

For $c\ge64$, $L=\log_2(2c)$ satisfies $L^2\le c,\ L\le c/8$ by decreasing
ratios. The factor limit $s$ satisfies $s^2\le ac/6$. Expanding Seed with
$s\le a/2$ gives $ac^2/24+(c+1)a/2+3aL/4+9/4\le ac^2/16$ when $s>0$ (then
$a\ge2$). The tower is bounded by $ad(a-d)/2$. The resulting $U$ at $a=2c$,
even adding $L$, is below $3c^3/2$. For $a\le4c$, using $a^3\le4ca^2$ in the
negative cubic term leaves the three positive coefficients on p. 5, positive
already at 64 and increasing.

In the low-rank cubic comparison use $x=d/a,\ y=\mu/a,\ b=1-x-y,\ v=s/a$. The
two bounds for $\kappa$ give $vb(b+4y/3)$ and $by^2+vb^2$ after doubling and
scaling the extra lift terms. The saving in step 2 gives the paper's lower
penalty since both square-root expressions with $\pm\delta/2$ increase up to
$\delta=1/256$. Maximizing the piecewise linear expression in $v$ needs only
$v=\min(m,R)$ and $m=\min(x,y)$. On each rectangle $x^2(1-x)$ is increasing,
$b(b+4y/3)$ decreases in each coordinate, and the penalty uses a lower bound
on $x-2(R-z)$ before taking the positive part. `bounds.py` rounds the square
root **up** on grid $2^{-18}$ and splits both axes. All 566 accepted
rectangles close by depth 11 with minimum margin $6687193/28991029248000$. The
resulting marked log bound is $2a^3/27+(a-d)d/2-\mu^2+2$.

For $5\le c\le63,\ \max(1,19-c)\le a<256$, I used upper log units $1/32$ via
bit length of $n^{32}-1$. The small inventory caps are from step 3. The first
case $(14,5)$ gives $1399801/4096<356$. The totals are 13752 whole orders by
width and exponent, then 151190 chief ranks, 26337 relative ranks and 45214
absolute marked ranks. Each non-whole test pays at most
$2^{-\lceil\log_2(a+1)\rceil}$ of the endpoint per rank. For a layer I first
ignored the saving and maximized at the largest detecting dimension. Where
needed I checked every feasible $s$ with $D(s)\ge\mu$. I also checked each
$N(c,2c-1)\le3c^3/2$ for widths 6 through 63.

For $a\ge\max(256,4c)$, $k\ge j$, so $t(d-t+k)$ increases to $\min(j,d)$ and
is bounded by $j(d-j+k)$, also when $d<j$ since $k\ge j$. Combining $k^2+jd$
gives $a^2+j(2d-a)-j^2$. For widths 5–8, $\epsilon\le4$ at width 5 by
$t\le3,j\le5$, and otherwise $\epsilon\le J(2c-1)$. Expanding
$k(d+\epsilon)+jd$ gives the stated linear bound. Completing the rank squares
gives the two low-rank additions $a^2/24$ and $3a^2/8$ in their respective
formulas. The labels cost at most $a$ bits since $(a+1)^3\le2^a$. On high
ranks the derivative difference increases as its slope is $c-2$ or $c$. I
evaluated the three polynomials at the cut and obtained all Newton
coefficients by alternating binomial sums through degree three in each
variable. Constants are positive and no coefficient is negative, for each
fixed width and for $c=64+u,\ a=4c+v$. This pays at most half relatively and
half absolutely. There is no untested width between the finite and polynomial
ranges.

### Prime and composite sectors (pp. 8–14)

For a nonzero binary quadratic form the polar rank is even. On its
nondegenerate quotient there are at most two types, by splitting into planes.
Each plane is hyperbolic or anisotropic, and two anisotropic planes have a
totally isotropic diagonal plane so are hyperbolic together. A nonzero radical
functional allows arbitrary changes of the complement's linear term by
shearing. This gives $N_d=\lceil d/2\rceil+2\lfloor d/2\rfloor$ types
including the nonzero linear form. If the automorphism image has index $I$,
the root space has at most $I$ translates, so each constituent orbit has at
most $I(2^t-1)$ elements. After normalizing one form, count independent
completions from the entire pool and divide by completions of that same first
vector within a space. This gives p. 8, including the unrestricted Gaussian
cap. In logarithms $1+N_d I(2^t-1)\le N_d I2^t$, so the slope bound follows.

For $d\ge3a/5$ with $w=a-d>0$, the lift term is at most
$(w-t)D(d)+t(w-t)(w-2)/2$. Its forward difference is
$-D(d)+(w-2t-1)(w-2)/2\le-a^2/10$ if $w\ge2$. With slope at most $a^2/10$,
take $t=1$. Expanding at $d=2a/3$ leaves a constant $1-5a/6$ beyond
$2a^3/27-a^2/18$ and a concave quadratic in the deviation, with gain at most
$35a/48$ by completing the square. This suffices from 10.

For two-step growth charge $2^{2a}$ per binary group. At $a\ge64$, a quarter
of the weight pays groups with $m_2\ge2^{2a+2}$. Otherwise, when $D-t\ge2$,
the lower weight gives $\log I\le a+3w+2t+8$. If unavailable, the unrestricted
slope $D-t\le1$ suffices. Both logarithm ceilings on p. 9 are at most $a/8$ by
dyadic bands. Thus high ranks meet the slope test and $a^2/18>3a+2\ell+L+4$.
For low ranks the root constant, slope and lift divided by $a^3$ give $R,T$ on
p. 9 using $s\le\min(d,t),\ \kappa\le J(t)$. The alternative complete tower
costs at most $x(1-x)/2$ in these units. Using
$Q(a+2)=2a^3/27-8a/9-32/27\ge2a^3/27-a$ leaves overhead $(13/4+2z)z^2$. I
bounded each factor on the four $z$ intervals intersecting $0\le z\le y$,
using zero as a safe upper replacement for a negative endpoint in a lift term
when $b=0$. All 4284 boxes close by depth 10 with minimum gap
$7183/22649241600$. The elementary group fits directly. The second quarter
pays all unpaid groups, giving $b(a+2)\ge2^{2a+1}b(a)$.

For prime odd part, either the odd group is normal or the quotient by the
2-core is $C_p\rtimes C_{2^j}$ with faithful complement. This follows from
solubility, the Fitting centralizer and cyclic automorphisms. A trivial odd
top action in the latter case centralizes the core by the 2-group automorphism
kernel and gives a characteristic odd subgroup of the normal preimage. The
joint normal and zero-depth charge is therefore bounded by the action count in
§5. The orders of 2 modulo the five primes are $2,4,3,10,12$. Direct valuation
checks give one factor of $p$ at the first multiple. The binomial expansion of
a $p$-th power adds exactly one valuation and exponents prime to $p$ add none.
Thus the total is $m+v_p(m!)$, $m=\lfloor d/f\rfloor$. I checked the five
strict power inequalities and all parts up to 64 directly from linear group
orders. Consequently $4W\le 2^{6a/5+3}$, covered by growth for $a\ge64$. At
smaller exponents the code uses the Gaussian test and the smaller of the
nonzero-line tree and unmarked-root bound, including the catalogue caps.

For $p=3,\ 10\le a\le63$, the sign count on the dual comes from averaging
independent tuples. The fixed-vector count $x$ is a power of two. At
$x\ge2^k$, keeping just the last factor variable and evaluating the rest at
$2^k$ gives the claimed affine bound. At smaller $x$ its lower-bound side is
nonpositive. Transitivity bounds tuple orbits by the index. In `cofactors.py`,
if the unpaid condition requires $AI<B(h+bI/n)$, then for $An>Bb$ the last
possible integer is $\lfloor(Bhn-1)/(An-Bb)\rfloor$. I intersected all these
ceilings with $|\mathrm{GL}_d|$. The residual signs use the pool and lift
bounds. Rank-specific supply is valid because endpoint kernels stay in the
Frattini group. Comparing zero and $2/3$ at each rank and charging both
nonnormal sectors absolutely gives maximum use below $97/100$ at all 54
exponents.

For the nontrivial $C_3$-action write $u=d-2r$. After extending scalars the
moving eigencharacters have multiplicities $r,r$. Degree-two weight zero has
dimension $D(u)+r^2$, with the other two multiplicities equal. This justifies
the two Gaussian factors over fields of sizes 2 and 4. A semilinear inverting
involution has a fixed basis by the two fixed combinations on p. 10. On the
fixed part only Jordan rank remains. In descending the third term, its central
involutions contain a simple odd module by normality and invariance. In
reverse, odd action on a marked root is unique up to kernel conjugacy. For
each compatible extension class the automorphisms above the action form an
extension by a 2-group of homomorphisms, hence the odd lift is unique up to
the same equivalence. Inflation removes exactly the root. At subsequent depth
$i$, the remaining allowance $t+\kappa+si$ contributes at most itself to the
fixed dimension or half rounded down to moving multiplicity. A moving step
costs twice the latter multiplicity but consumes two depths with nondecreasing
bound. I summed both step sizes with their exact word count in the early
interval. Later each starting multiplicity is at most $D(d)-2d+2$ by convexity
and checking $2\le d\le5$ directly. Including the binary word cost saves
$(2d-3-t)(w-t)$. If negative, count ordinary marked cores and use uniqueness
of the odd lift instead.

For the unmarked $S_3$ count, fix the odd action in a Sylow 3-group and
conjugate its inverter into a Sylow 2-group of its normalizer. An inverting
conjugator is corrected by an inverter there. Appending the last column to an
upper triangular square-zero operator gives image or kernel-minus-image counts
$2^k,2^{n-k}-2^{k-1}$. Induction by Pascal's rule bounds rank $k$ counts by
$\binom nk2^{k(n-k)}$. Fixed homomorphisms out of the top cost at most
$(d-k)\dim L_i$ from its Jordan blocks. Fixed dimensions decrease on subspaces
and on quotients here by equality with coinvariant dimension. Two lifts of an
involution differ by a fixed element at each layer. Hence
$(d-k)(k+w)\le e^2/4$, yielding the stated unmarked exponent after adding
$e+11d/5$.

For $64\le a\le259$ I checked all ternary depths $e=a-1$, allowing one eighth
relatively and one quarter absolutely. The code uses both marked and unmarked
payment tests, caps the index by $2^{d^2}$ if inflation is too small, and
includes the elementary case. For fixed $s\bmod 3$ the saved exponent is
affine between the two kinks $r,3J(t)/(2t)$. The integer endpoints and three
neighbors on each side suffice to maximize it. For $e\ge256$ the low-rank
quadratic after adding the marked charge and lift saving is
$-x(1-x)/2+(1+x)y-2y^2\le(1-2x+5x^2)/8\le1/5$.
The remaining $e^2/45$ exceeds $4e+8$ and $5\lceil\log_2(e+1)\rceil\le e/4$.
At high ranks the unpaid index slope including $L$ is at most
$7e^2/100+4e+L+14\le e^2/10$. If $D-t<3$ the unrestricted slope suffices. The
high-rank result leaves $e^2/36>5e$ after the unmarked charge, covering the
linear terms and logarithms by the same dyadic estimate. Both quarters, the
eighth and the normal and split quarter total at most $7/8$.

For §6, normal odd Hall actions into the three Sylows have at most $2^d+16^d$
or $8^d$ possibilities. For other sources, putting the cyclic generator into
Jordan form costs at most $2^n$ partitions. The normalizer modulo its
centralizer embeds into the 2-group of automorphisms of the cyclic image, so
the conjugator can be corrected inside a Sylow as on p. 12. This gives both
alternatives for $B_t(n)$. Indecomposables trivial on $N$ factor through the
Sylow image. The rest form a summand of the induced restriction of dimension
$qh$. Each eligible copy has dimension at least 2, at least 3 for the four
larger primes and at least 4 for nontrivial $A_5$ by simplicity and the
missing factor 5 in $|\mathrm{GL}_3(2)|$. This gives $U$ by choosing copies.
Odd invariants are exact by averaging, and a simple constituent in the moving
restriction has multiplicity at most $\lfloor h/r\rfloor$. Its endomorphism
dimension is at most its dimension since evaluation on any nonzero generator
is injective. Thus each of $t$ cocycle values after averaging over $N$ costs
at most $\max(u,\lfloor h/r\rfloor)\dim L_i$. Zero moving dimension forces the
normal odd case for soluble $H$. In the other two types average over the
5-cycle. It and the transposition generate $S_5$ by conjugation, and with the
double transposition instead the product has order three, giving order
divisible by 30 in simple $A_5$, hence all of $A_5$. This leaves a single
generator value, even for $h=0$. Restriction and the center flag give $eD(t)$
final bits.

For 5 and 7 the finite tests start at 9, for 11, 13, 9 and 15 at 8. I checked
through 259. I used exact Gaussian endpoint sums for the composite start and
the primes below 25, then the best single-rank power, including the bit from
$|\mathrm{GL}_d|\le2^{d^2-1}$. The total prime use rounded up per million
peaks at 575184, 668189, 282716, 314210 respectively. Twice the absolute
composite use divided by the endpoint lower bound peaks at at most 307544 and
80527 per million, both at 8. The corresponding relative reserves are
$5/16,4/8$. The prime tests include $1/32$ per positive depth. For sums of
powers I rounded tiny terms **up** to one common unit, keeping 48 high bits in
layer sums and at least 90 in scaled endpoint comparisons. The uniform source
bounds below also permit early exits when even a whole rank fits one unit or
pays relatively. No discarded low bit can lower a charge.

From $a=260$ each depth has $e\ge256$. Weighting by $q^{-i}$ gives
$U\le(\exp(1)q)^{h/r}\le2^{3h}$. Counting at most four terms per bucket and
$e+1$ choices gives $X_1,X_2$ on p. 14. Widths are 4 to 8 with minimum 6 for
rank two. At $d\le3e/5$ the extra quadratic terms are at most
$3e^2/8,39e^2/50$ by maximizing $3dw/2,5dw/2+J(d)$. At high rank $D(d)-2w>16$
so the relative credit increases in width. At minimum width the differences
after four reserve bits are $2d^2-ed+6d-9e-24-\ell$ and
$7d^2/2-2ed+23d/2-15e-44-\ell$, increasing in $d$. Substitution of
$3e/5,\ \ell\le e/4$ gives the two relative margins on p. 14. Expanding
$Q(e+4),Q(e+6)$ gives the other two. Each has positive value and positive
derivative at 256 with positive quadratic coefficient. Thus each depth costs
at most $1/8$. Five or four composite depths fit, and the primes have at most
two positive depths plus the earlier quarter. This completes the inclusive
joins.

## Premises

There are no consumed native claim rows in the frozen argument, no pending
dependencies, explicit conjectural assumptions or batch order. I rely on the
identified external results in their stated domains and on published catalogue
coverage and numerical data, assuming the supplied extracts faithfully
reproduce their sources. I have not verified the underlying classification or
rebuilt the external libraries. The following reading depths concern
statements or entries unless specified.

* **Sylow intersections.** Mazurov–Zenkov, *Intersections of Sylow subgroups
  in finite groups* (Cambridge, 1998, pp. 191–197), Summary, Theorems 1 and 2.
  Claims checked in the publisher's HTML preview to the extent of the supplied
  end of Theorem 1 and body of Theorem 2. The latter says $i_p(G)\le3$ for
  every finite group and prime. The definition as the minimum number
  intersecting in $O_p(G)$ and initial simple hypothesis are supplied in the
  supplementary readings §1, outside that HTML cut. I also checked the actual
  simple conjugate-intersection assertion in Burness–Huang,
  arXiv:2508.03479v1, p. 2 Theorem 2. For finite nonabelian simple groups and
  $p\mid |G|$, the core is trivial and a Sylow subgroup meets a conjugate
  trivially. I use $p=2$ after evenness. Simultaneous conjugation makes the
  first subgroup any prescribed Sylow $P$. On $G/P$ a point then has trivial
  stabilizer in $P$, giving $|P|\le|G|_{2'}$. For arbitrary $H$ with
  $O_2(H)=1$, the three-subgroup version likewise gives a free orbit on two
  copies in Cartesian product, repeating a subgroup if necessary. Hence
  $2^j\le q^2<2^{2c}$. Neither external proof was inspected.
* **Independent safeguard for the truncated definition.** The general
  inequality also follows without the second intersection theorem. In the
  soluble radical $R$, $O_2(R)=1$, so its 2-part embeds in the odd Fitting
  linear factors as in step 3. For odd prime $p$, the valuation for rank $b$
  is
  $b\,v_2(p-1)+h\,v_2((p+1)/2)+v_2(h!)$, $h=\lfloor b/2\rfloor$, by factoring
  successive differences of squares (odd exponents preserve valuation). This
  is at most $b\log_2 p+h\log_2(p+1)\le2b\log_2 p$. Thus $|R|_2\le|R|_{2'}^2$.
  In the radical-free quotient each simple factor with odd part $m_i\ge15$ has
  order at most $m_i^2$. Its outer order is at most
  $\lfloor2\log_2 m_i\rfloor\le m_i/2$, directly at 15 and by monotonicity
  from 17. The permutation 2-part is at most $2^t$ for $t$ factors.
  Multiplying the socle and outer bounds gives the required square bound for
  that quotient too.
* **Simple orders.** Jaikin-Zapirain–Pyber, *Annals of Mathematics* 173
  (2011), p. 808, first paragraph proving Corollary 13.2. I checked the
  invoked statement of at most two nonabelian simple isomorphism types per
  fixed order, exactly the seed requirement. Hung–Moretó arXiv:2301.00446v2,
  p. 8 before Theorem 4.1, gives the pairs $L_4(2),L_3(4)$ and
  $\Omega_{2n+1}(q),\mathrm{PSp}_{2n}(q)$ for $n\ge3$, odd prime power $q$.
  The ATLAS v3 title field for $A_8$ confirms the $A_8=L_4(2)$ naming. These
  are checked restatements. Kimmerle–Lyons–Sandling–Teague (1990), Theorem 5.1
  itself was unavailable and unread. I used the numerical multiplicity
  directly.
* **Outer order.** Kohl's two-page preprint (metadata 2007), p. 1 Theorem 1,
  checked for nonabelian finite simple $S$, $|\mathrm{Out}(S)|<\log_2|S|$,
  with left subscript 2. I checked Glasby–Praeger–Rosa–Verret
  arXiv:1712.05520v2, p. 7 Lemma 2.3(b) including the opening hypothesis in
  the excerpt. A proper subgroup of index $m$ exists, for example the identity
  subgroup. The weak bound suffices and becomes strict since the order has an
  odd divisor. These are statements only.
* **Odd order.** Feit–Thompson (1963), *Pacific Journal of Mathematics* 13, p.
  775, Chapter I §1 Theorem. I checked the statement that all finite odd-order
  groups are soluble. It excludes every odd nonabelian simple factor. I did
  not inspect its proof.
* **SmallGrp 1.7.0, Besche–Eick–O'Brien.** I checked `doc/overview.xml` lines
  9–18 and 60–70 for one representative per isomorphism type and coverage
  through 2000 except 1024, including the authors' caveat about accuracy. I
  checked `doc/organisation.xml` in the same tree lines 13–55 and 525–587 for
  layer precedence and order 512. Eick (2005), *Computational Group Theory*,
  §6.1 p. 165, supplies independent description of the construction scope, not
  a verification of every entry. In SmallGrp I inspected the dispatcher in
  `gap/small.gi`, the small-prime cases in `gap/smlgp1.g`, layer selection and
  counts in `small2/smlgp2.g` through `small8/smlgp8.g`, especially functions
  11 and 17 of layers 3 and 4 and the split totals of layers 2 and 5. My count
  used the transcribed multiplicity rules, every top-level list length in
  `small[25]/*.z`, and explicit large-order totals, testing for missing and
  duplicate orders. It gives 1999 orders totaling 423164062. The binary counts
  through exponent 9 are $1,1,2,5,14,51,267,2328,56092,10494213$.
* I checked `small7/smlgp7.g` lines 163–205, 225–241 and GAP 4.15.1
  `lib/grp.gd` lines 571–593 for the inclusive rank ranges and
  minimum-generator definition. The intervals are contiguous and the two
  rank-seven rows give $10494173-10493062+1=1112$ and
  $10494200-10494174+1=27$. For the quotient sample all orders $2^jq$,
  $0\le j\le5$, are at most 992. The split order 864 in layer 2 lines 14–28
  and 75–112 has blocks `small2/sml864.{a,b}` of 2500 and 2225. The totals for
  odd parts 9, 15 and the eight width-five values are 1313, 1486 and 10237. I
  inspected the presentation-code conventions in `lib/randiso.gi`. I did not
  construct each encoded group or rely on interpreting its stored subgroup
  properties. Step 3 independently establishes every selected mathematical
  quantity.
* **Simple-group coverage and data.** I checked GAP 4.15.1 `grp/simple.gd`
  lines 71–99 and `grp/simple.gi` lines 15–21, 682–816. The inclusive iterator
  without the omission option merges the non-$L_2$ list beginning 60, 360,
  2520 and the prime powers of $L_2$ using $x(x^2-1)/\gcd(2,x-1)$, skipping
  duplicates 4, 5, 9. The relevant further parameters are 7, 8, 11, 13. From
  16 even the half-polynomial exceeds 2016. The example stopping at 2000 alone
  would not suffice. I checked the initial simple table in Tubbenhauer's *What
  is… Burnside's theorem?* (2022), p. 4, and the six actual ATLAS v3 title,
  order and Out fields in the supplied extracts. In order
  $A_5,L_2(7),A_6,L_2(8),L_2(11),L_2(13)$, the orders are
  $60,168,360,504,660,1092$ and the outer orders $2,2,4,3,2,2$. The last two
  odd parts are 165 and 273. These are checked catalogue statements and
  entries. Their classification proofs are outside this review.

### Other theorem interfaces

Remote-only references in the source list were unread. I used the following
direct arguments for the needed facts beyond elementary finite group, field
and linear algebra. The background citations to earlier asymptotic results on
p. 2 are not premises.

* A finite $p$-group's maximal subgroups are normal of index $p$ by the strict
  normalizer property (let the subgroup act on its cosets and count fixed
  cosets modulo $p$). Thus the Frattini subgroup is precisely powers times
  commutators and a lifted basis generates. The top automorphism kernel acts
  freely on all lifts of a fixed basis, a $p$-power set, and is a $p$-group.
  Finite nilpotent groups are products of normal Sylows by the normalizer
  property. The product of the normal prime cores is therefore the Fitting
  group $F$. In a soluble group if $C(F)>Z(F)$, take a minimal normal subgroup
  inside $C(F)/Z(F)$ in the quotient by $Z(F)$. Its preimage is
  central-by-abelian and nilpotent normal, thus lies in $F$, a contradiction.
* A simple nonabelian group cannot have Sylow 2-order two by the sign of its
  regular permutation action. For the two-prime assertion, such a simple group
  would have a nonidentity class of prime-power size $p^a$ by taking an
  element central in the other Sylow. For any nontrivial irreducible complex
  character $\chi$ with degree prime to $p$, the class sum acts by
  $p^a\chi(x)/\chi(1)$, an algebraic integer from the integral class
  multiplication table. Character values are sums of roots of unity, so Bézout
  gives integrality of $\chi(x)/\chi(1)$. All conjugates have modulus at most
  one. A nonzero norm would force equality and a scalar matrix, impossible by
  faithfulness and trivial center. Hence these characters vanish there. The
  regular character at $x$ would now make 1 divisible by $p$ among algebraic
  integers, impossible. The regular multiplicities are the degrees by complete
  reducibility (average projections) and evaluation of maps from the regular
  module at identity. Applying this argument to composition factors proves
  solubility at two-prime orders.
* For abelian kernels the product on a section and kernel is determined by its
  factor set. Associativity is the cocycle identity and changing the section
  adds a coboundary. For a short exact coefficient sequence, a class mapping
  to zero can be corrected by a lifted cochain to take values in the
  submodule. This supplies the degree-two subadditivity used throughout. For
  restriction injectivity at index coprime to the coefficient prime, take
  homogeneous equivariant cochains on tuples of group elements. On the
  subgroup a primitive for the restriction pulls back along any
  subgroup-equivariant coset retraction. The resulting differential is
  cohomologous to the original cocycle as a subgroup cochain. Explicitly the
  prism between identity and retraction $r$ sends a tuple $(x_0,\ldots,x_n)$
  to the alternating sum of $(x_0,\ldots,x_i,rx_i,\ldots,rx_n)$. Deleting
  vertices cancels all interior terms in boundary plus prism of boundary. Thus
  the original cocycle has a subgroup-equivariant primitive. Sum its group
  translates over cosets and divide by the index to obtain a group-equivariant
  primitive. This works also for a nontrivial action on a finite primary
  center. At coprime order positive cohomology vanishes by restriction to 1.
  In particular abelian extensions split and complements are conjugate (degree
  one measures differences of sections). For a normal prime-power kernel
  iterate on a characteristic central elementary subgroup, lifting a
  complement to the quotient first. Conjugacy follows by aligning the quotient
  complements first, then working in their preimage. These are all the coprime
  splittings used here.
* Finite-dimensional modules split into indecomposables by dimension descent.
  On an indecomposable every endomorphism is invertible or nilpotent by the
  stable kernel-image decomposition. Nonunits are closed under addition, since
  if two summed to a unit, rescaling would give two nonunits summing to
  identity while one is nilpotent. For two decompositions the identity on a
  summand is the sum of the maps through the other summands by projection and
  inclusion. Some composite is a unit, so the corresponding other
  indecomposable is isomorphic and may be exchanged using the projection
  isomorphism. Passing to the quotient and inducting proves the needed
  uniqueness. For odd groups in characteristic two, averaging a projection
  splits every invariant subspace.

## Verdict and limits

**refutation-failed.** I found no counterexample or missing essential
deduction in the supplied version's proof of the entire weak inequality. The
conclusion uses the stated literature results and the SmallGrp and
simple-group data at their published scope. I did not prove the external
classifications, check a formalization or certify the author's software
environment. Grading and acceptance are outside my assignment.
