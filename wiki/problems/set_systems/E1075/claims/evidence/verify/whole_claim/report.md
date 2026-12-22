---
name: problems/set_systems/E1075/claims/evidence/verify/whole_claim/report
title: "Problem 1075 — independent review of the written counterexample"
desc: |
  The reviewer returned refutation-failed on 22 December 2026 UTC for
  the written counterexamples at every uniformity at least five.
created: 2026-12-22T04:09:12Z
updated: 2026-12-22T04:09:12Z
---

# Problem 1075 — independent review of the written counterexample

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh isolated
context, with no part in authorship, development or prior use of this
argument. I tried to refute the entire assigned mathematical claim, including
its consequences. The independent derivations and attacks are in this report.
No computation supplies evidence for the verdict.

**Subject.** I examined the 2026-12-22 03:59:31 UTC freeze on 2026-12-22 at
04:02–04:05 UTC. The following paths and sections identify the frozen text.

- `wiki/problems/set_systems/E1075/_index.md`, Statement and Formulation,
  reproduced in `subject.md` lines 7–26.
- `wiki/problems/set_systems/E1075/claims/2026_09_05_gu.md`, Claim,
  mathematical assertion for v7, reproduced with scope in `subject.md` lines
  28–52. This covers the simple finite hypergraphs, unnormalized Lagrangians,
  blow-ups, extension to all integers $r\ge5$, normalized jump consequences
  and baseline.
- Anonymous, *Counterexamples to Erdős Problem 1075*, Zenodo v7, 8 September
  2026, DOI
  [10.5281/zenodo.22667633](https://doi.org/10.5281/zenodo.22667633), archive
  `erdos-1075/paper/PROOF.tex` and companion `PROOF.pdf`. I read the supplied
  TeX extract as text throughout, including all retained lines 14–19, 21,
  29–42, 48–79, 104–603, 606–608 and 636–721. I checked the overlapping
  argument against all five pages of the print selection (original pp. 3–7).
  Below, line numbers refer to the TeX source and page numbers to the original
  print.
- I read the entire supplied `subject.md`, `verification.md`
  (`docs/verification.md`) and all six print excerpts named under Premises
  below.

This was the permitted and actual mathematical reading. I used the unchanged
extraction alone. I saw no earlier assessments, private advocacy, sibling
findings or other excluded communications. There was no outside search, access
to a working version or use of a formalization. I did not check archive
identity, blanked passages, web status, or the fidelity of any separate formal
statement. My assessment is of the written argument in the specified edition.

## Restatement

Put $\rho_r=r^{-r}$ and $\alpha_r=r!\rho_r$. For each integer $r\ge5$ and
**each** real $\gamma>\rho_r$ there is a real $\epsilon>0$ such that for every
size cutoff there exists a finite simple $r$-graph $H$ of order $N$ above that
cutoff with

$$
e(H)\ge (1+\epsilon)\rho_rN^r,\qquad
e(H[S])<\gamma |S|^r\quad(\varnothing\ne S\subseteq V(H)).
$$

The choice of $\epsilon$ may depend on $r,\gamma$ and must work along
unbounded orders. The construction at $r=5$ uses, for each integer $n\ge2$, a
graph $G_n$ of order $2n+7$ for which

$$
\rho_5\bigl(1+1/(4(3n)^3)\bigr)\le \lambda(G_n)\le \rho_5+1/(24n).
$$

Here $\lambda$ maximizes the sum of edge products over nonnegative vertex
weights of sum one, once per unordered edge. These are polynomial maxima on
nonempty compact simplices. The number $n$ indexes templates, while $N$ is the
order in the problem.

The proposed constant $c_r>\rho_r$ would have to work for all positive
excesses and every sufficiently large host at each excess, forcing at least
$c_r m^r$ edges on $m=m(N)\to\infty$ vertices. The above conclusion excludes
every such constant at each $r\ge5$, so it defeats the universal statement for
$r\ge3$. Neither $r=3$ nor $r=4$ is decided separately. The value $\rho_r$
itself works for every $r\ge3$. With density $e/\binom Nr$, a jump at $\beta$
requires some gain $a>0$ such that for every $\eta>0$ and every integer
$m\ge r$, all sufficiently large hosts of density at least $\beta+\eta$ have
an $m$-vertex subgraph of density at least $\beta+a$ (lines 70–79). The first
non-jump is $\alpha_r$ for each $r\ge5$.

## Construction and lower bound

Lines 104–146, 148–218, pp. 2–3, (1.1)–(1.2) and (2.1)–(2.5). There are $2n$
indexed vertices and seven others. For an $H_1$ triple the sole $A$ fixes the
index. Of the other two vertices exactly one belongs to $\{B_i,C\}$. The other
ranges over $n-1$ remaining $B$'s and three $D$'s. For $H_2$ the sole $B$
fixes the index and the distinguished pair is $\{A_{i+1},C\}$. In each family
there are $2n(n+2)$ different triples, including at $n=2$. Intersections with
$\{U,V\}$ separate the two lifted families and the single extra edge. This
gives exactly the three multilinear terms in (2.4), without ordering factors.

At (2.5), $w,u+v,A,B,c+D$ are each $1/5$, with $D=1/(5n)$. Both splits of the
remaining two factors in each cubic are into equal weights $1/5,1/5$. Thus the
two cubics each equal $1/125$ and the ordinary edges give $\rho_5$. The last
edge gives $1/(100(15n)^3)=\rho_5/(108n^3)$, strictly positive. This weighting
only needs to witness a value. Optimality is unnecessary.

## Weakest steps

### 1. A length-independent loss at the end of the path

Lemmas 4–5, lines 224–362, pp. 3–5, (3.1)–(3.8). In Lemma 4, for $x,y\in[0,1]$
put $p=y(2-y)$. Twice the slack in (3.2) is $x^2-2px+p=(x-p)^2+p(1-p)$. For
$y\ge1$ the potential is already maximal at $y$. For $x>1>y$ its drop is
$(1-y)^2/2$. These cases include arbitrarily large scaled terms. From any
entry at least $1/3$, the suffix down to the final zero costs at least
$\psi(1/3)=5/18$. Earlier costs are nonnegative. Otherwise every successor
contributes a factor at least $4/9$ to its predecessor's cost, giving $2/9$
from total mass at least $1/2$. This includes length one and equality in the
mass threshold.

For Lemma 5 normalize the bottom weights to sum one. In the first product the
two factors after $a_i$ have sum $1-A$ and half-difference $b_i-\beta$, where
$\beta=(B+D-c)/2$. In the second they have sum $1-B$ and half-difference
$a_{i+1}-\alpha$, where $\alpha=(A+D-c)/2$. This remains true for $a_{L+1}=0$.
With the manuscript's $E$ the weighted sum of the squared deviations times
their preceding weights, use

$$
1/27-X(1-X)^2/4=(X-1/3)^2(4/3-X)/4.
$$

For $X=A,B$, the last factor $(4/3-X)/4$ is at least $(1/3+D)/4\ge D/3$. With
$\delta_X=X-1/3$, $S=|\delta_A|+|\delta_B|$, the excess of
$s\delta_A^2+(1-s)\delta_B^2$ over $s(1-s)S^2$ is
$(s|\delta_A|-(1-s)|\delta_B|)^2$. Consequently the total deficit $\Delta$
from $1/27$ is at least $s(1-s)DS^2/3+E$, even at $s=0,1$.

For $S\ge11D/20$ the first term suffices since $121/1200>1/10$, including
$D=0$. Otherwise $D>0$ and $D\le1-A-B\le1/3+S$ gives $D\le20/27$ and
$A+B\ge7/27>1/4$. The identities $\alpha=D+\delta_A+\delta_B/2$,
$\beta=D+\delta_B+\delta_A/2$ give lower bounds $D-S>0$. Their original
expressions give upper bounds $1/2$. Thus the alternating list
$a_1/\alpha,b_1/\beta,\ldots,a_L/\alpha,b_L/\beta,0$ has sum at least
$2(A+B)>1/2$. Its $2L$ successive costs have coefficients $s\alpha\beta^2$ and
$(1-s)\beta\alpha^2$ in $E$, including the last step from $b_L/\beta$. Each
coefficient is at least $s(1-s)(D-S)^3$. Lemma 4 gives the full second term of
(3.7).

I checked (3.8) by expansion, obtaining the coefficients $21,3,-27,11$ on both
sides of the decomposition of 90 times the difference. Independently, at
$x=S/D\in[0,1]$ the combined coefficient of $s(1-s)D^3$ is bounded below by

$$
f(x)=x^2/3+2(1-x)^3/9.
$$

Its derivative is $2(x-(1-x)^2)/3$. Its minimum is $(13-5\sqrt5)/18$ at
$(3-\sqrt5)/2$, strictly above $1/10$ since $56^2>25^2\cdot5$. This checks the
narrow margin without assuming that either loss term suffices alone.

### 2. The extra edge at arbitrary top weights

Lemma 6, lines 364–440, pp. 5–6, (3.9)–(3.12). The final $H_2$ term of $T_L$
is exactly $b_Lc(A+D)$. The rule allows every $A_j$ there, including for
$L=1$. With $h=w$, $q=u+v$, $t=A+B+c+D$ one has $h+q+t=1$. Either $q=0$ or
$t=0$ kills all terms. Otherwise set $s=u/q$, $d=D/t$, $z=s(1-s)d^3$. Scaling
the two cubics by $t^3$ and using $\prod d_j\le(D/3)^3$ gives

$$
P_{T_L}\le (hqt^3/27)(1-27z/10)+(q^2t^3/27)z .
$$

At $0\le z\le1/4$ both coefficients are nonnegative. Applying
arithmetic–geometric mean to $q,t/3,t/3,t/3$ and then $q/2,q/2,t/3,t/3,t/3$
gives the two bounds in (3.10), including the factor four. After division by
$\rho_5$ the bound is affine in $z$. At zero it is $F=5^5h((1-h)/4)^4\le1$ by
the same inequality with five entries. At $1/4$ it is

$$
(13/40)F+(1-h)^5=(8125/2048)h(1-h)^4+(1-h)^5\le1,
$$

since $8125/2048<5$ and these terms fit in the expansion of $(h+1-h)^5$. This
covers $h=0$ where the extra edge can carry everything. The bounds do not
require simultaneous equality in two different optimizations. Weights $1/5$ on
one edge and zero elsewhere attain $\rho_5$, yielding the exact maximum.

### 3. Cutting a cycle without changing the remaining polynomial

Proposition 2, lines 444–489, pp. 6–7, (4.1)–(4.2). I tested the apparent
mismatch that the open last link admits $A_1$, while the cycle excludes its
successor from the last choice. Start the new order at $k$ with $a_k\le A/n$.
Give the missing first $A$ weight zero. The $H_1$ contribution at $k$
vanishes. For $H_2$ with successor different from $k$, the deleted vertex was
a possible last choice and the total $A$ changes to $A'=A-a_k$. For the
predecessor $k-1$ the first choice can only be $C$ and the last choice has
mass $A'+D$. This agrees with the open term $b'_nc(A'+D)$ because the newly
permitted first $A$ has weight zero. The extra edge survives. These checks
also work for $n=2$. The introductory description of a deleted vertex as a
path means the restriction in (4.1). Exchanging $A_i,B_i$ via the new lists
$(B_i),(A_{i+1})$ and swapping $U,V$ handles a cut at a $B$ as well.

The remaining mass is $1-a_k$ and homogeneity costs a factor $(1-a_k)^5$, so
the remaining polynomial is at most $\rho_5$. Every removed monomial contains
$a_k$ once. Its other four vertices form a different unordered set for each
such edge. The sum of their products is at most $(1-a_k)^4/24$ by counting
ordered terms in the fourth power. This is the ambient polynomial derivative,
with no differentiation along the simplex. The total removed is at most
$a_k/24\le1/(24n)$. Combined with Lemma 3 this proves both bounds, strict
approach from above and convergence, without a monotonicity claim.

## Strongest attack

I tried to evade the path penalty by spreading the weights over many links and
letting the last weights decay slowly. For $a_i=b_i=D=1/(3L)$ and $c=1/3-D$ in
the normalized bottom system the cyclic deficit is zero. The open path loses
only $(1-s)D^3$ at the very last link. Lowering the terminal weight could in
principle remove even this loss. In the near-balanced region any such taper
must still pay the suffix cost in Lemma 4, or the full mass cost if all
entries stay below $1/3$. Shifting the totals to reduce that cost encounters
the other term of (3.6). The internal minimum of $f$ above tests where their
sum is least effective. Allowing the top weight $h$ to tend to zero then
suppresses the penalty but also suppresses both ordinary cubic terms. For $h$
near zero the more dangerous endpoint is $z=1/4$, controlled by the binomial
bound above. Thus the attack leaves no excess over $\rho_5$ for any length.
The corresponding issue is real in the four-uniform variation discussed below.

## Blow-ups, lifting and problem quantifiers

**Theorem 1, lines 491–530, p. 7, (4.3).** Fix $n\ge2$ so
$1/(24n)<\gamma-\rho_5$ before increasing $M$. For $M$ a positive integer, the
class sizes in order $W$, each of $U,V$, each indexed vertex, $C$, each $D_j$
are $6nM,3nM,6M,6(n-1)M,2M$. They sum to $30nM$. Dividing by this sum recovers
(2.5). Counting transversals directly, each cubic on these class sizes gives
$(6nM)^3$, the ordinary families together give $(6nM)^5$ and the last edge
contributes $(3nM)^2(2M)^3=72n^2M^5$. The relative excess is
$72n^2/(6n)^5=1/(108n^3)$.

For any blow-up of a simple $r$-graph $G$, class counts $k_v$ in a nonempty
set of size $m$ give exactly $m^rP_G((k_v/m)_v)$ induced edges. Each
transversal determines its unique template edge, and no class is repeated.
Zero counts, $m<r$ and the whole vertex set are allowed. Thus
$\lambda(G)<\gamma$ gives the required strict upper bound simultaneously for
all sets. Every subgraph on that set has at most the induced count.

**Corollary 7, lines 532–590, pp. 7–8.** Just attaching $q=r-5>0$ singletons
to an already growing host would give only $O(N^5)$ edges. The manuscript
attaches them to the template **before** taking a blow-up. The polynomial
factors into the old polynomial and the product of the new weights. With old
total $t$, its upper bound is $\lambda(G)t^5((1-t)/q)^q$. Arithmetic–geometric
mean on five entries $t/5$ and $q$ entries $(1-t)/q$ bounds the multiplier by
$5^5/r^r$. Equality holds at $t=5/r$ with an old maximizer rescaled and each
new vertex of weight $1/r$. At $t=0,1$ the product vanishes for $q>0$. For
$q=0$ there is no change and $t=1$. All templates have nonempty vertex set.

It follows that
$\rho_r(1+1/(108n^3))\le\lambda(G_n^{+q})\le \rho_r+5^5/(24nr^r)$. Choose
$n\ge2$ to make the latter strictly less than $\gamma$. After multiplying all
old class sizes by five and using $30nM$ for each new class, the order is
$30nrM$ and the count is the old count times $5^5(30nM)^q$. This is exactly
$(1+1/(108n^3))(N/r)^r$. The same class-count formula applies and $M$ can grow
without changing the excess. Taking $\rho_r<\gamma<c_r$ defeats the desired
conclusion at every positive size on an unbounded sequence of hosts. No
assertion for every order is required.

## Density, endpoint and historical formulations

**Normalized jump, lines 70–79, 115–119 and 606–608.** For $k\ge r$ let
$R_k=r!\binom{k}{r}/k^r$, positive and tending to one from below. Given any
proposed jump gain $a>0$, choose $\rho_r<\gamma<(\alpha_r+a)/r!$. The hosts
have density at least $\alpha_r+\alpha_r\epsilon$. Fix a single $m\ge r$ so
large that $r!\gamma/R_m<\alpha_r+a$. Every $m$-vertex subgraph then misses
the target density in arbitrarily large hosts. Small sets need no uniform
asymptotic approximation. This supplies both the one fixed positive density
excess and the one fixed order needed to negate a jump.

The endpoint interpretation works in both directions. A jump with gain $a$
would give the required subgraphs at each fixed order, using excess
$\alpha_r\epsilon$. Choose strictly increasing sufficient host thresholds for
successive orders and use the largest reached order. Its density bound gives
at least $(\alpha_r+a/2)m^r/r!$ edges eventually. Conversely, for fixed
density excess $\eta>0$, large hosts meet the unnormalized hypothesis with
$\epsilon=\eta/(2\alpha_r)$ by $R_N\to1$. The proposed conclusion would give
growing subgraphs of density at least $r!c_r>\alpha_r$. On each sufficiently
large one the average density over all subsets of a prescribed order $m\ge r$
equals its density, since each edge appears in the same number of subsets.
This gives a fixed positive jump gain, independent of $\eta,m$.

**Baseline and smaller densities, lines 54–59 and 77–79.** The 1964 estimate
identified below is $o(N^r)$ at each fixed part size $\ell>1$. A host with at
least $\delta N^r$ edges for fixed $\delta>0$ therefore forces
$K^{(r)}(\ell,\ldots,\ell)$ eventually. Choose increasing thresholds also at
least $r\ell$ as $\ell$ increases. Taking the largest reached $\ell$ gives
$m=r\ell\to\infty$ and $\ell^r=\rho_rm^r$ edges in the complete multipartite
subgraph. For $\beta\in[0,\alpha_r)$, density $\ge\beta+\eta$ with $\eta>0$
implies at least $\eta N^r/(2r!)$ edges eventually. For any fixed $m\ge r$
take $r\ell\ge m$. The complete partite subgraph has density
$\alpha_r/R_{r\ell}\ge\alpha_r$. Subset averaging gives an $m$-set of density
at least $\alpha_r$, hence gain $\alpha_r-\beta$ independent of $m,\eta$. This
includes $\beta=0$ and proves minimality once the endpoint fails.

As a separate check of the qualitative input, take a family of at least
$\delta N^r$ ordered tuples of distinct entries on $N$ points, for fixed
$0<\delta\le1$. It contains a product of $r$ sets of size $\ell$ for large
$N$, by induction starting with one coordinate. At least $(\delta/2)N^{r-1}$
prefixes have at least $\delta N/2$ extensions each, by summing their numbers
of extensions. For $N\ge4\ell/\delta$ each such prefix admits at least
$(\delta/4)^\ell\binom N\ell$ choices of a common last set of size $\ell$, by
the product formula for binomial coefficients. Averaging gives one last set
admitted by at least $(\delta/2)(\delta/4)^\ell N^{r-1}$ prefixes. Apply
induction to those prefixes. Distinctness within every tuple forces all the
sets to be disjoint. Taking all orderings of host edges proves the needed
qualitative forcing independently.

**1974 and 1990.** The 1974 print uses integer parts on both sides. The
constructed orders have exactly integral input counts at the chosen
$\epsilon$. Since $(c_r-\gamma)m^r>1$ eventually, the output also falls short
of $\lfloor c_rm^r\rfloor$ for all large $m$. The 1990 definition uses
infinitely many indices and growing subgraphs. Along the blow-ups of a fixed
lifted template $G$ the largest attainable limiting density is exactly
$r!\lambda(G)$. The upper bound follows from the class-count argument and
$R_m\to1$. For attainment take $\lfloor Mx_v\rfloor$ in each class for a
maximizing vector $x$. Each class has size at least $M$ and the selected order
is $M+O_G(1)$, so its proportions tend to $x$. The strict input inequality in
the print is met by halving the constructed excess. Thus no fixed positive
increase above $\alpha_r$ is forced even under that sequence convention. The
last threshold in the supplied 1990 excerpt actually prints $n!/r^r+c_r$,
whereas the preceding threshold is $r!/r^r$. The literal former grows beyond
one. The endpoint comparison uses $r!$ as in the assigned definition and makes
no claim that the print uses that letter throughout.

**Template remarks, lines 594–603.** These are separate from the lift. With
$r-4$ link vertices and $r-2$ vertices in $\mathcal Z$, the extra edge has
weight at most $uv(D/(r-2))^{r-2}$, attained for an equal split. The
guaranteed cubic loss in the link terms is $(\prod w_i)(u+v)s(1-s)D^3/10$.
Thus for $r\ge6$ the small-$D$ comparison is an order comparison for fixed
positive top weights. It gives no uniform dominance when a link weight
vanishes, and Corollary 7 never needs that interpretation. At $r=4$ a power
comparison with a lower bound on loss alone would be inconclusive. An actual
open-path witness is $u=v=1/8$, $D=1/(4L)$, $d_1=d_2=D/2$, $a_i=b_i=D$,
$c=1/4-D$. There is no $W$. The first cubic equals $4^{-3}$ and the second
equals $4^{-3}-D^3$ by its last term. The value is
$4^{-4}+D^2/256-D^3/8>4^{-4}$ for $L>8$. At $r=3$ even the single top vertex
and a triple already require four vertices. These observations do not resolve
the problem at either smaller uniformity.

## Premises and reading depth

I found no native lemma or standing row used as a premise, no batch order, and
no pending or conditional dependency. The problem statement is the target. The
source's finite sums, simplex convention, density and jump definitions (lines
50–52, 70–76, 119–126) are meaningful directly on the domains used. The
argument uses ordinary real arithmetic, compactness, homogeneity, elementary
inequalities and finite counting. The direction of reliance is Lemma 4 to 5 to
6, then 6 with 3 to Proposition 2, then the two blow-up arguments and their
consequences.

- **Zenodo v7, proof verified** for the retained mathematical argument
  identified above, Theorem 1, Proposition 2, Lemmas 3–6, Corollary 7 and the
  stated endpoint consequences. The printed pages agree with the overlapping
  formulas. The proof of the lift is in the text on p. 8.
- **Erdős 1964, claims checked.** *On extremal problems of graphs and
  generalized graphs*, Israel J. Math. 2, p. 183 defines the $r$-graph and the
  complete product, p. 184 the least forcing count $f$, and p. 185 gives
  Theorem 1 (5). The upper bound for integers $r\ge2$, $\ell>1$,
  $N>n_0(r,\ell)$ is $f(N,K^{(r)}(\ell,\ldots,\ell))\le N^{r-1/\ell^{r-1}}$. A
  larger edge count suffices by edge deletion. Only the fixed-$\ell$
  consequence above is used. The quantitative proof was outside the excerpts.
- **Erdős 1974 and 1990, formulations checked.** *Extremal problems on graphs
  and hypergraphs*, LNM 411, p. 79 (end) and p. 80 (opening), and *Problems
  and results on graphs and hypergraphs: similarities and differences*,
  Mathematics of Ramsey Theory, p. 15 (section 2). These are historical
  comparisons. The assigned Statement fixes the quantifiers.
- **Unread originals.** Erdős 1971, pp. 2–3, (5) and following consequence, is
  cited for the subthreshold jump fact, proved here from the checked 1964
  statement and also independently. Peng 2009, proof of Theorem 1, p. 763, is
  credited at lines 549–551. The lift was verified directly. The references
  for terminology, including Frankl–Rödl 1984, and the other bibliography
  entries are not imported theorems. I do not certify priority, citation
  history or the contents of unavailable articles.

## Checklist

- **Quantifiers and scope — survives.** No upgrade from almost all to all and
  no exceptional sets lost. The order progression is unbounded, every nonempty
  set is tested and one fixed $m$ suffices for non-jump. The historical
  subsequence convention was checked separately.
- **Circularity — survives.** No equivalent target is assumed. Induction is
  absent from the core proof. The independent counting check strictly
  decreases tuple length to one.
- **Model and convention changes — survives.** The exact transversal count
  proves the transfer from continuous maxima to discrete induced subgraphs.
  Density factors and floors are explicit. No appeal to convergence of relaxed
  objects or to syntactic similarity of model classes occurs. Classification
  of axiom extensions is inapplicable.
- **Finite and statistical overreach — absent.** There is no sampling,
  correlated evidence or finite extrapolation. Both averaging arguments count
  incidences exactly.
- **Uniformity and carried hypotheses — survives.** Length is arbitrary, and
  the cubic constant is absolute. The template and excess depend on $r,\gamma$
  only. Positive denominators, nonnegative masses, distinct vertices and
  integral class capacities were checked. The historical extremal threshold
  depends on the fixed part size.
- **Extremal conclusions — survives.** The path and lift maxima are attained,
  and both bounds on the cyclic maximum use edge products in the same units.
  The endpoint and the sequence maximum were checked in binomial density
  units.
- **Consequences and composition — survives.** The bounds, strict subset
  inequality, universal refutation, baseline, jump equivalence and smallest
  non-jump follow at the strengths claimed. The optional template variation is
  not an input. No missing premise is needed for the theorem.
- **Computation — inapplicable.** No numerical certification, bracket,
  periodic-window calculation, finite search, harness, failure input or exit
  status supports this proof.
- **Reproduction — inapplicable.** There is no mathematical code, reported
  rerun, cached gate or coverage claim to reproduce. Independent analytic
  checks are retained above.
- **Source and verdict fidelity — survives within scope.** The statement and
  assigned proof match at the cited locators. The historical differences are
  recorded explicitly. No verifier quotations were supplied for review.
  Verdict words are given in full.

## Verdict

**refutation-failed** for the frozen written counterexample and its assigned
consequences. I found no essential gap. The universal Problem 1075 statement
fails, with counterexamples at every $r\ge5$. This is a mathematical review
only. It establishes neither a result for the separate cases $r=3,4$ nor a
formal proof check.
