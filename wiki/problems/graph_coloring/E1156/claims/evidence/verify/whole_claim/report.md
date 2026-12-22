---
name: problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/report
title: "Problem 1156 — independent review of the written proof"
desc: |
  Review for Problem 1156. The single weighted mean on p. 9 is incorrect.
  The finding concerns the November proof.
created: 2026-12-22T05:17:13Z
updated: 2026-12-22T09:29:10Z
---

# Problem 1156 — independent review of the written proof

***

## Subject and independence

**Reviewer.** GPT-6, independent mathematical reviewer, charged to refute the
full statement or its argument. I had a fresh context, no role in developing
this proof or using it in other work, and no exposure to author deliberations,
prior assessments, grading, excluded communications, or searches. I used only
the unchanged supplied extraction frozen at 2026-12-22 03:46:11 UTC.
Examination date 2026-12-22 UTC.

**Subject.** I read the following sections reproduced in `subject.md`, with
the stated conventions.

- `wiki/problems/graph_coloring/E1156/_index.md`, Statement and Formulation,
  including the distinction between a bounded number of arbitrary values and a
  bounded interval.
- `wiki/problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer.md`,
  Claim, Covers and Depends on.
- `library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/`,
  mathematical summary in `_index.md` and `theorem_1_1.md`. I read the full
  supplied `proof.pdf`, Howe, Huffman, Kohlmeyer and Kruer,
  *Anti-concentration of the chromatic number of a dense random graph*,
  Hexagon 2611.00582v1, dated 17 November 2026, pp. 1–16, §§1–6. Page
  references without another source refer to this PDF.
- The rest of `subject.md`, the supplied `verification.md`
  (docs/verification.md), and the four allowed premise files, at the depths
  identified below. I used text extraction and inspected print for critical
  displays. I did not consult a working copy, other versions, external
  sources, or builds. This is a mathematical review. All independent
  derivations and the witness are below. There is no computational certificate
  or rerun dependency.

**Verdict.** **proof defective; statement unresolved**. The exact-label
calculation on p. 9 omits an avoidance cost of order $\log n$ in the exponent
at the $1/3$ transition. The claimed single mean is too large by a factor
tending to infinity. This invalidates the normalization of the relative second
moment on pp. 9–10. The defect concerns the argument for Theorem 1.1. I found
no counterexample to the theorem or to its stated implications for the two
questions.

## Restatement

For each integer $n$, independently include each of the $\binom n2$ possible
edges on $[n]$ with probability $1/2$. Let $\chi_n$ be the least number of
colors in an ordinary proper vertex coloring. For each fixed real $0<d<1/4$
and each $\eta>0$, the claim is that there is $n_0(d,\eta)$ such that for
**all** $n\ge n_0$,

$$
\sup_{t\in\mathbb R}\Pr(\chi_n\in[t-n^d,t+n^d])<\eta.
$$

No distribution across graph orders is needed. This would rule out asymptotic
concentration on **any** sequence of deterministic sets of uniformly bounded
cardinality, with no restriction on their diameters. It would give the strict
bound $<1/2$ eventually for every real center $f(n)$ in the open window of
radius $\omega(n)$, for every positive divergent $\omega$ eventually bounded
by such an $n^d$. The order threshold can be taken independent of the center.

## Strongest attack and weakest step 1 — the exact-label single mean

### The missing event

At $\phi\to1/3$, let $Y$ be the *entire* family of independent $b=a-1$ sets
and $H$ their union of internal pairs, as on pp. 4–6. The conditioning in §3.2
explicitly retains this whole family even after trimming the possible
matchings. Thus on the product law with $H$ absent one must avoid every
independent $b$-set outside $Y$. Write $\mathcal A$ for this avoidance event.
Use $c=b-1$, $Q=\binom b2$, $N=\binom n2$, $m=\binom nb q^Q=n^{4/3+o(1)}$, and
$\kappa=mQ/N$. Throughout this calculation $p=q=1/2$ and $L=\log n$.

Fix a residue $V$ of size $x\asymp n$ in the range used on p. 9 and a retained
cap partition $\pi$. Its $f$ internal pairs include $h=h_\pi\le n^{2/5}$ in
$H$, at most one per class. Write $R$ for the other $f-h$ pairs,
$k_c=\Theta(n/L)$ for the number of classes of size $c$, $\theta=f/(qN_x)$,
and $\lambda_V=f|H[V]|/N_x$. For every size-$c$ class $C$, and every
$v\notin C$ having no $H$-neighbor in $C$, the candidate $C\cup\{v\}$ is
outside $Y$. Once $R$ is forced absent, it needs just the $c$ edges of a star
to be absent. The excluded stars have summed probability

$$
\nu+o(1),\qquad \nu=k_c(n-c)q^c=\Theta(L).
$$

Indeed $q^c=\Theta(L^2/n^2)$, and $O(c\Delta_H)$ exclusions per class and an
odds tilt $O(L/n)$ change the sum by $o(1)$. The construction also works with
$v$ restricted to $V$, giving a positive constant times $L$. Hole separation
leaves these stars in place. The analogous stars one level higher appear
explicitly on p. 12 with exponent $-\nu$.

Here is a relative estimate to rule out compensation by the many other
avoidance events. With the centered edge weight of §3.2 and the specified
tilt, I obtain **at most**

$$
q^f 2^h \exp\{-pf^2/(2qN_x)-\lambda_V-\nu+o(1)\}
\tag{A}
$$

for the conditional mean on the p. 9 range. The printed equality has the same
expression with $-\nu$ deleted. An upper bound suffices to contradict that
equality.

### Controlling candidates that already touch a hole

I give details of the error estimates, since an unconditional first-moment
count of stars alone would be inconclusive after rare conditioning. The
following bounds hold on the typical geometry used on pp. 4–5. Use ordinary
$b$-labels and amalgamate close pairs into their $(b+1)$-vertex hulls, each
complete in $H$ except for at most one pair. A missing hull pair must be
present under $\mathcal A$, so we may assume $R$ contains none. Otherwise the
conditional mean is zero. Set $e_H(B)=|H[B]|$. Uniformly for these $R$ of
degree at most $b$,

$$
\begin{split}
\sum_{B\notin Y,\ e_H(B)>0} q^{Q-e_H(B)}
&\le n^{2/3+o(1)},\\
\sum_{B\notin Y,\ e_H(B)>0,\ R[B]\ne\varnothing} q^{Q-e_H(B)}
&=o(1).
\end{split} \tag{B}
$$

Here and below the candidate $B$ has size $b$.

To check the geometry, the conditional overlap sum from p. 2 starts at
$n^{-2/3+o(1)}$ for intersection two. The sum for sizes 3 through $b-2$ is at
most $n^{-5/3+o(1)}+n^{-2+o(1)}$, by the ratio on p. 2, and size $b-1$ costs
$n^{-1+o(1)}$. Multiplication by $m$ excludes the intermediate sizes. A close
pair has at most $n^{1/3+o(1)}$ expected choices in total. Another label
meeting its hull in at least two vertices and going outside it has conditional
cost $n^{-2/3+o(1)}+n^{-1+o(1)}$, counting bounded intersections and
extensions of nearly the whole hull separately. For the latter, after
excluding intermediate intersections with either original member, the only
large intersection for a label going outside is the common $(b-1)$-core.
Within a complete hull there can be $b+1$ labels. The bound of three on
ordinary components applies after such hulls have been separated. In an
ordinary component each new label meeting an earlier one in a pair costs
$n^{-2/3+o(1)}$ for a bounded list of predecessors, since each intersection
contributes at most one previously required pair. Four labels therefore cost
$n^{4/3-3(2/3)+o(1)}=o(1)$.

Distinct components use disjoint required pairs. Counting one incident label
from each gives the factorial bound $(mb/n)^r/r!$ at a vertex, hence
$\Delta_H\le n^{1/3+o(1)}$ with high probability. Nontrivial components
through a vertex have first cost $n^{-1/3+o(1)}$, so the edges belonging to
multiple bases and the missing hull pairs have bounded degree. A vertex
outside a base has boundedly many neighbors in it. Indeed, outside the
component of the base, a new label through the vertex and one of the base
vertices costs $n^{-2/3+o(1)}$ and contributes at most a bounded number of
contacts. Ten disjoint components suffice even after summing over the base and
vertex. Common neighbors of two vertices outside their common bases are
likewise bounded. A path through a third vertex using two distinct supporting
labels from different bases has total cost $n(n^{-2/3+o(1)})^2$ for fixed
endpoints, allowing the constant overlap factor within an ordinary component.
A single hull containing both endpoints is already a common base. The outside
adjacency bound ensures that a component used in such paths can account for
only boundedly many intermediate vertices, so ten disjoint witnesses suffice
over all pairs. These counts use only disjoint support products across
components, followed by dropping the disjointness restriction in the numerical
upper bound.

For any $j$-set meeting a largest base in $M$ points, writing $e$ for its
number of $H$-edges, summing codegrees and using convexity on the degrees
gives

$$
2e^2/j-e\le Me+O(j^2),\qquad e\le Mj/2+O(j^{3/2}).
$$

Indeed an ordinary edge has at most $M+O(1)$ common neighbors in the set, a
nonedge outside hulls has $O(1)$, and bounded-degree exceptions contribute
$O(j^2)$.

For (B), first suppose a base contains $b-r\ge0.6b$ points. Then $r\ge1$
unless $B$ is a label or lies inside a hull. Nonlabel sets inside hulls
contribute at most $n^{1/3+o(1)}$ to the first sum and nothing to the second.
For $r\ge1$ the upper bound for each $r$ is

$$
n^{4/3+o(1)}\binom{b+1}{r+1} n^r\,2^{-(b-r)r+O(r)}
$$

by outside adjacency. Fixed $r$ gives $n^{4/3-r+o(1)}$, and $r\ge 11$ gives at
most $n^{4/3-(0.2-o(1))r+o(1)}$. When $r=1$ and $B$ must meet an $R$-pair, the
outside vertex has only $O(b^2)$ choices instead of $n$. This proves both
required bounds for large base intersections.

Otherwise expand $2^{e_H(B)}-1$ in nonempty marked edge subsets, which pays at
least half the weight when $e_H(B)>0$. For a uniform $b$-set the probability
of containing $j$ prescribed vertices is at most $(b/n)^j$. A connected marked
support on $j$ vertices costs at most

$$
n(j\Delta_H)^{j-1}(b/n)^j
\min\!\left(2^{\binom j2},\,2^{0.3bj+O(j^{3/2})}\right).
$$

One may order its vertices along a rooted spanning tree. For bounded $j\ge2$
this is $n^{-2(j-1)/3+o(1)}$. For $j\ge 40$ it is at most
$n^{2/3-(1/15-o(1))j}$. Products bound disjoint supports. Thus the sum starts
at $n^{-2/3+o(1)}$, before multiplying by $m$. For the second bound, a
required $R$-pair involving any still unassigned vertex costs another
$n^{-1+o(1)}$. For pairs wholly inside marked vertices we need only consider
one 2-support, one 3-support, or two 2-supports, as larger costs are already
$o(1/m)$. One 2-support cannot contain an $R$-pair. A 3-support with such a
pair has at most $O(n\Delta_H b)$ choices by taking the path between its
endpoints and requiring them to be $R$-neighbors. Two 2-supports joined by an
$R$-pair have $O(n b\Delta_H^2)$ choices. Multiplication by $(b/n)^3$ or
$(b/n)^4$, respectively, and by $m$ gives $o(1)$. This proves (B).

### Avoidance ratios under forcing and tilting

Let $P_t$ denote the product law after setting $H$ absent and giving free
pairs in $V$ present-edge log-odds increment $t$. Write $P_t^R$ for the
further forcing of $R$ absent. Split candidates into $U$, which avoid all
$R$-pairs, and $T$, the others, writing $D_U,D_T$ for avoidance. The following
three comparisons control the exact ratio.

1. **Denominator.** Harris and the product lower bound give

$$
P_0(D_T\mid D_U)\ge \exp\{-\kappa|R|+o(1)\}.
$$

For candidates not meeting $H$, a union bound over prescribed $R$-pairs gives
total mean at most $\kappa|R|$, and their individual probabilities are $q^Q$.
The others have total $o(1)$ by (B). The quadratic log errors are $o(1)$.

2. **Tilting the unchanged candidates.** I get

$$
\log\frac{P_\theta(D_U)}{P_0(D_U)}\le \kappa f+o(1).
$$

For a free pair $e$ in $V$, write $p_t,q_t$ for its present and absent
probabilities. Conditional on avoiding all $U$-candidates not using $e$, let
$d_e$ be the probability some incident candidate succeeds if $e$ is made
absent. Harris gives $q_t d_e\le \kappa+r_e$, where $r_e$ is the sum of the
untilted probabilities of incident candidates touching $H$. The contribution
to the log derivative is $p_t q_t d_e/(1-q_t d_e)$, by conditioning on $e$.
Since $q_t d_e\le1/2$, this is at most $p_t(\kappa/(1-\kappa)+O(r_e))$. Now
$\sum_e r_e\le Q n^{2/3+o(1)}$ by (B). Integrating from 0 to $\theta=O(L/n)$
gives $p\theta N_x\kappa+o(1)=f\kappa+o(1)$, using $f\kappa^2=o(1)$. Forcing
$R$ has no effect on $D_U$.

3. **Changed candidates.** Retain first the generic $T$-candidates, having
   exactly one $R$-pair and no $H$-pair. Their mean under $P_\theta^R$ is
   $2\kappa|R|+o(1)$. Indeed conditional on a prescribed $R$-pair, a random
   $b$-set contains another such pair with probability $n^{-1+o(1)}$, or an
   $H$-pair with probability at most $n^{-2/3+o(1)}$, by the two maximum
   degrees. Both errors times $\kappa |R|\le n^{1/3+o(1)}$ vanish. Tilting
   multiplies individual probabilities by $1+O(\theta b^2)$. Retain next the
   stars described above, of mean $\nu+o(1)$.

For an absence event $E_i$ in this list after avoiding $U$ and the preceding
events, its conditional probability is at least

$$
P_\theta^R(E_i)\left(1-\sum_{j\sim i,\ j\text{ prior}}
P_\theta^R(E_j\mid E_i)\right),
$$

where adjacency requires a common **free** pair. First condition on avoidance
of nonneighbors, independent of $E_i$, then use the union bound and Harris
with the pairs of $E_i$ fixed. The sum of the subtracted joint probabilities
is $o(1)$.

- For a generic current candidate and prior generic or hole-free
  $U$-candidate, the conditional overlap sum is at most $n^{-2/3+o(1)}$ by p.
  2, allowing a factor two for a forced pair. Multiply by the generic mean.
- For prior $U$-candidates meeting $H$, sum in reverse order. Given one such
  success, a generic candidate at intersection at least three costs
  $n^{-1+o(1)}$ in total by the same overlap sum. At intersection two, its
  $R$-pair cannot lie within the prior candidate, so that the $n^{-2/3+o(1)}$
  term gains $n^{-1+o(1)}$ by the degree bound on $R$. Multiply by the first
  bound in (B).
- A prior generic or $U$-candidate meets $C$ in at most two vertices, because
  $C$ has at most one hole and the candidate has at most one $R$-pair. It can
  therefore make a star at most four times as likely. Each pair belongs to at
  most two of the chosen stars, giving total joint cost
  $O(q^c Q(m+n^{2/3+o(1)}))=o(1)$. Distinct stars share at most one edge and
  each has at most $O(c)$ neighbors, costing $O(\nu c q^c)=o(1)$.

Multiplying the sequential avoidance probabilities gives

$$
P_\theta^R(D_T\mid D_U)\le \exp\{-2\kappa|R|-\nu+o(1)\}.
$$

Combining 1–3 and using $\kappa h=o(1)$ yields

$$
\frac{P_\theta^R(\mathcal A)}{P_0(\mathcal A)}
\le \exp\{-\nu+o(1)\}.
$$

Finally the contribution before this ratio, with $W=\exp(\theta(M_V-pN_x))$, is

$$
q^{f-h}\exp\left\{-p\theta(f-h+|H[V]|)
+\tfrac12pq\theta^2 N_x+o(1)\right\}
=q^f2^h e^{-pf^2/(2qN_x)-\lambda_V+o(1)} .
$$

The Taylor errors are bounded by
$O(N_x\theta^3+\theta^2(f+|H[V]|)+\theta h)=o(1)$. This proves (A). It applies
uniformly to the partitions actually retained on p. 9. Truncating the weight
or imposing more witness conditions can only decrease this upper bound. Even
the slot average cannot undo it. Expanding the hole multiplier over at most
$n^{2/5}$ distinct classes with disjoint marked edges gives an upper bound
$(1+o(1))e^{\lambda_V}$ by replacing $(x)_{2j}$ with $x^{2j}(1+o(1))$ and
summing the exponential series.

### Why this changes the verdict

The one-sided negative-threshold estimate (3.1) can drop the extra
suppression. Its use as a relative single-mean normalization for the
**positive** threshold cannot. The slot normalization on p. 9 counts holes in
already known labels. These new stars require no hole. The p. 9 sparse pair
calculation cancels the ordinary pair and hole activities against the printed
single mean squared, and p. 10 concludes a relative moment $1+o(1)$. The upper
bound just proved makes that denominator too large by at least
$e^{2\nu-o(1)}$. A large positive first-moment margin does not make this a
relative $o(1)$ error. One would need a matching single lower bound and a pair
estimate with the corresponding two avoidance factors, including the treatment
of coincident and intersecting stars and of all other newly likely candidates
under two partitions. A deterministic rescaling of every weight leaves the
relative moment unchanged. The calculation on p. 12 addresses a different
conditioning, with no large forced hole graph. It does not supply the required
estimates here.

This is a nonempty asymptotic regime. The real function $\alpha_0(x)$
increases to infinity with derivative $O(1/x)$ for large $x$. Taking the first
integer above each crossing of $j+1/3$ gives $\phi\to1/3$. Neither fixed
adjacent interval in §§2–5 covers that sequence with a fixed margin. In
particular $n a^C/\mu^3=o(1)$ in §5 cannot be assumed uniformly on approaches
from below. Thus this gap survives the subsequence argument even if all the
other comparisons hold.

## Weakest step 2 — lower roots, residue moments and transfer

I also attacked the remaining links independently of (A). These are checks of
the written argument and of the scale of the errors it needs. They are not a
replacement proof of the omitted conditional comparison.

**Profiles, pp. 1–2.** Use $A=2/\log 2$ in the rest of the report. Stirling
and the successive binomial ratio give $\mu=n^{\phi+o(1)}$, $m\asymp n\mu/a$
in the interior. At an endpoint $\alpha_0-b=1+o(1)$ gives $m=n^{1+o(1)}$ and
$\mu_{b-1}=n^{2+o(1)}$. The entropy identity follows by summing $\log k_i!$
errors over at most $O(L)$ sizes. Normalization and mean matching cancel the
derivative of the tilt. For an insertion the log change is
$u(y-\log x)-\log Z_c+\log j+o(1)$, yielding (1.4) since
$(x)_u/x^u=1+O(a^2/n)$. The centered tilt has variance bounded above and
bounded away from zero on compact mean-gap ranges, so the single-step error is
uniform. The root location follows by the first-moment threshold and $L_0$
estimates below. Adding $b$ to the cap changes the log optimum by at most
$j\log(1+O(1))=O(n/a)$ at the old tilt, giving an $O(n/a^3)$ bracket by the
slope. The entropy and rounding errors $O(a^2)$ are smaller than the margins
later used.

**Planting, pp. 2–4.** Conditional on one successful $b$-set, the sum of
overlapping successes at intersections $2,\ldots,b-1$ is
$O(ma^4/n^2)+n^{-1+o(1)}$. Splitting the successive ratio at a constant
fraction of $b$ bounds the middle by the endpoint tails. Disjoint pair
supports are independent, giving the variance and the size-biased one-step
variation bound. Contraction costs $O(1/L)$ over $\lfloor\sqrt m/L\rfloor$
insertions. Counting ordered disjoint vertex blocks and dividing by $s!$ gives
(2.1). At endpoints the proposed deletion cutoff has negative log expectation
of order $s\ell$, with $\ell=o(b)$, leaving the residue gap compact. In the
interior $g(w)\ge w^2/2$ bounds the cutoff by $(\log 2)\phi+o(1)$ with slack
to $0.701\phi$. The first six weights about 3.5 give the claimed $8/208$ upper
mass at gap one since the omitted positive tail shifts the truncated mean by
less than $4/208$ and the required mean exceeds 3.55. Thus $0.0499$ permits a
fixed positive entropy loss when this estimate is used.

For the lower matching mass the shared indices of two samples must themselves
be disjoint, giving $P_J(P_s/P_J)^2/P_s^2=1/P_J$. At $J\le10s_1^2/T$ the
exponent is $n^{1-2\phi+o(1)}$. At $s_1$ the adverse slope is at most
$1.05A/(2\cdot26)<0.061$, strictly below $0.07$. Concavity controls the
intervening tail. The bounded-difference argument must be applied to the log
of the small-matching **sum**, which includes the empty term and permits
deletion of a label. It need not hold for the exact-size matching count. The
resulting displacement $n^{1-\phi/2+o(1)}$ and $n^{2\phi+o(1)}$ edits times
$O(L)$ are both $o(n/a)$. The edit estimate follows by conditioning on
previous indicators, splitting according to whether any neighbor is
successful, and using independence from the entire nonneighbor family. The
$a$-labels add at most $O(X_aL)$ in the transition log. The small portion is
increasing through planting, and the terminal large portion is bounded at all
bracket locations by the same annealed estimate. Conditional drift follows
from cancellation of $q_I$ and the chord bound. The worst drift exponents
deducted from $(1+\phi)/2$ are $2.2\phi$ below 0.07, $0.15$ up to 0.15 and
$\phi$ above it, giving at least the claimed exponents. The exponential
estimate for stopped bounded increments is valid because total drift divided
by $O(L)$ diverges. Left limits of the distribution functions do give the
uniform interval comparison. I found no defect in this root shift itself.

**Negative thresholds, pp. 4–6.** Harris gives the asserted one-sided
unweighted bound. The connected-component slot denominator is a single falling
factorial on all selected vertices. The estimates underlying (B) explain why
controlling large base intersections separately is necessary. A base of size
$b-h'$ inside a slot costs at most $n^{1-h'+d(w)+o(1)}$ at fixed $h'\ge1$, by
the exact binomial ratio, and bounded support size $j$ costs
$n^{2-j+(j-1)\phi+o(1)}$ in the log expansion. The near-base bound for very
large deletions may discard the $n^{2\phi+o(1)}$ labels in pair contacts
before taking product probabilities, at $o(n)$ vertices lost. Marking $O(1)$
deletions per other label costs $o(n)$ in the log. The large-component
correction $g(z)/z$ is below 0.15 for $z\le0.24/0.95$, and below 0.183 up to
$0.314$ with slack at the actual bound $0.24/(1-0.701/3)$. The large-residue
exponent is bounded by $\max(0,d(w)-\phi)+0.183A<0.99$. This is consistent
with absorption in the exponential mass gap. At the transition the first and
third hazard estimates above with no tilt and no stars give the **upper**
suppression in (3.1). Hoeffding with displacement larger than a constant times
$b^2\sqrt{mn}$ pays the $2^n$ union bound. The resulting $n^{1/6+o(1)}$ after
multiplying by $f/N_x$, and the higher $n^{d(w)+o(1)}$ with $d(0.05)<0.15$,
are below $n^{1/5}$. The costs of splitting the next larger classes are
controlled by their expected counts and Markov. No lower bound matching (3.1)
follows from this calculation.

**Product weights, pp. 6–8.** In (3.2) the conditional hazard is at most the
marginal by Harris. Bonferroni on previous neighbors gives the covariance
correction, with triples from two neighbors or one neighbor and its previous
outside neighbor. Repeated indices only cost
$O((\max p_i)\Delta_2+\sum p_i^2)$. For (3.3), marking a $c$-set with
probability $1-e^{-\gamma}$ represents exactly its exponential penalty. The
free-edge covariance for one common pair is $p/q$ times the product.
Candidates with two or more newly forced pairs can be discarded for an upper
bound but need a separate check for equality. In the one-partition product
calculation the near-full cases also pay a tag, unlike the stars in (A). At
$w\le\min(0.05,0.701\phi)+o(1)$,

$$
S=n^{d(w)-\phi+o(1)},\quad
\mu_c(n)\max z_A\le n^{1.15+o(1)},\quad
\mu_c(n)(\max z_A)^2\le n^{0.24+o(1)} .
$$

Here $d(w)-\phi<0.09$ and $2d(w)-\phi<0.24$. A generic third label meeting a
pair of small-overlap labels at one specified free pair costs $n^{-0.85+o(1)}$
at worst, against a two-label total $n^{0.30+o(1)}$. For nearly full
intersections use the small number of outside vertices and their required
cross pairs, as on p. 7. The edge completion of the square yields effective
tilt $f/(qN_x)$. The single-power exponent is
$(pf^2/(qN_x)+S)(\ell^2/2-\ell)$. Its quadratic growth justifies the stated
truncation. For two residues the typical local counts are $f\binom{|C|}2/N_x$
and $k_c(|C|)_c/(x)_c$. In (3.4) the two linear local terms and the positive
cross term thus leave exactly the negatives of the listed ordinary and
top-cell activities to $o(1)$ on the sparse cutoff. A transposition gives
bounded differences $O(a)$ and 2 by revealing a permutation and exchanging two
remaining symbols. The resulting $n^{1/5-o(1)}$ exponent survives the Hölder
loss of order $a^{-2}$.

**Identical mass and different residues, pp. 8–10.** Formula (3.5) is the
product of the squared class choices divided by the partial unordered
expectation. Equivalently it is the product of the single class choices times
the residual complete expectation divided by $E_p$. The latter division
matters when the full residue expectation is exponentially small. With
$w=bs/n$, the residual mean gap from $c$ is $(A-1-\phi+w)/(1-w)+o(1)$ and the
reference gap is $A-1-\phi+d(w)+o(1)$. Their difference divided by $A$ is
$[g(w)-w\phi/A]/(1-w)+o(1)$, bounded below by $-0.005+o(1)$. The size-biased
and class gaps agree up to $o(1)$ by the bounded second moment. At the right
endpoints of the three intervals the bounds from $r+C_r/\tau$ give brackets
greater than $1,0.68,0.17$ respectively, and the brackets decrease there over
the indicated intervals. The concave lower bound for $1-\tau\le0.6$ is
positive at 0.27 and 0.6 with positive slope at zero. For small $\tau$, Jensen
applied to the uniformly bounded $2^{\rm gap}$ moment controls the leftover
gap by $\log_2(1/\tau)+O(1)$, against the reference decrease
$2\log_2(1/\tau)+O(1)$ while $\tau\ge n^{-0.01}$. The class choices cost
$O(\tau x(1+\log(1/\tau))/a)$ in the log, and one must carry $1/E_p$ through
the near-identity sum.

For missing vertices the exact placement ratio is $(\tau x)_D/(x)_D$. A
scrambled row loses pairs of order $a^2/2$ against the regrouping entropy
$a\log s'$, leaving a gain of order $a\log(k/s')$ when the latter logarithm
diverges, since the gap error per row is $O(a\sqrt{1+\log(k/s')})$ and
$a\log k=(\log2)a^2/2+O(a)$. The exceptional-vertex count must save a row
choice for each prescribed missing vertex outside scrambled rows. The quoted
fixed-profile lemma alone cannot give this for different residues. In the
matching separation estimate the logarithm per covered vertex at 0.05 is
$\log2+\tfrac12\log(0.05/0.95)<-0.77$ before entropy. For $\tau\le0.01$,
$0.01^{br/4}$ gives a loss of $(\log100)A/4>3.3$ times $rL$, exceeding
$2(1+\phi)rL$. The arithmetic has slack. In the mixed case it is important to
trim the $b$-subsets of complete hulls while retaining the $a$-labels.
Rechoosing a largest size term **after** trimming is justified by the
polynomial number of choices. These large-deviation bounds cannot supply the
relative sparse estimate missing in (A).

**Transfer, p. 10.** The product count bias would cost $o(1)$ in variation
given relative second moment $1+o(1)$. In the sequential repair, the sentence
requiring a completed candidate for each added edge is too strong pathwise. An
early edge can be added because of a possible future completion that never
occurs. The expectation argument can instead use the conditional hazard. Given
the past and a required absent product edge the switching probability is
$pt/(1-qt)\le t$. Harris bounds $t$ by the sum of the probabilities of the
necessary future absences, and the increasing single weight bounds the
probability of the necessary past absences outside the forced class pairs.
This yields the displayed union bound $q^{Q-e_H(B)}r_\pi(B)2^{r_\pi(B)}$ after
averaging. The $\le3b/4$ cutoff gives leading pair activity $O(b^3/x)$, the
$c$-hit costs $n^{1+o(1)}/\mu_c(x)$, and multiplying by $O(m)$ gives the
claimed exponents. The truncation can be removed for this upper bound at a
relative single normalization cost $1+o(1)$. This argument applies only where
the repair budget exceeds these costs. At the transition a cost $n^{1/3+o(1)}$
is too large for the claimed $n^{1/4}$ comparison.

## Weakest step 3 — the Gaussian comparisons

**Seed law and one-count case, pp. 11–13.** The process error for $a$-sets is
$O(\mu^2a^4/n^2)+\mu n^{-1+o(1)}=o(1)$ for $\phi\le v<1$. The joint comparison
needs more than this scalar error. Avoidance of neutral sets is independent of
all forced pairs. Before planting, the expected nonneutral count under this
avoidance is bounded by the product mean by Harris. After planting, for any
further candidate, expand the product of the individual overlap multipliers
over distinct seeds, excluding the candidate itself. Sampling without
replacement bounds each coefficient by that for independent inclusion with
probability $|Y|/\binom na$. This gives $O(\mu(e^{2\lambda}-1))=o(1)$ on
averaging, with $\lambda=O(\mu a^4/n^2)+n^{-1+o(1)}$. Thus the two further
conditionings cost $o(1)$ on average, which is the comparison needed. The
incidence-cycle sum and tree tail are geometric since $\mu a^2/n=o(1)$.
Replacing a seed matters only when an old or new component is nontrivial. The
squared change then sums to $O(\mu^2 a^2L^2/n)=o(\mu L^2)$ by Efron–Stein. The
positive insertion gain $(1-\phi+o(1))L$ divided by the $K$-slope gives the
negative coefficient in (4.1).

With $S\asymp n/(a\mu)$, $\beta\asymp1/\mu$, the curvature cost $j^3/m^2$ is
$n^{1-2\phi+o(1)}$ and $\beta\sqrt m L=o(\sqrt\mu L)$ with a fixed margin
above $1/2$. The replacement of residue by core changes $S$ by
$O_P(Sa\mu^2a^3/n^2)=o_P(1)$. The core tag containment covariance is
$a\mu L_z/m$ by first choosing the contained $b$-set. Each of the $k$ top
classes also has $n-b$ external vertices, giving $k(n-b)q^b$ as on p. 12. Here
these are candidates forbidden by no-$a$ conditioning. For two partitions the
identical ones must be counted just once. Remaining stars sharing an edge have
joint cost bounded by the two terms on p. 12, both $o(1)$. In (4.3) the
quadratic term in $g$ cancels by expanding $(2f-g)^2$. The top-cell correction
to $S$ is $O(S(\beta+nq^b))=o(1)$. The cutoff $1-u<\zeta<1/2$ exists and the
intermediate error $O(\mu L)+S$ is below $n^{1-c_0}$ when $0<c_0<(1-v)/3$. At
high identity the missing-vertex bound $D\ge(a-O(1))h/2$ in $h$ differing
bounded forest components would make $n^{-D/2}$ summable against the stated
choices. With $H=\sqrt{S+a^2}\,L$ in the truncation, $H=o(\sqrt\mu L)$, as
required by (4.2). I found no analogous missing single-star term here.

**Two-count case and cubic terms, pp. 13–15.** For $1/3<u\le\phi\le v<2/3$,
$B=b^2S^2/n$ and $R_3=m\beta^3$ have exponent $1-2\phi+o(1)$, strictly below
the $(1-\phi)/2$ exponent of $\sqrt S$. They need not vanish. The two-point
law with nonzero probability $1/(16b^2+1)$ gives the specified mean and
variance. I checked the cancellation by writing $U_v=\beta/(4b)+\xi_v$. Under
the forced-class tilt a vertex contributes

$$
\log\mathbb E e^{-c_vU_v}
=-c_v\beta/(4b)+c_v^2\beta^2/2+O(a^{O(1)}\beta^3)
$$

for $0\le c_v\le2$. In two fields, subtracting twice the single log cost, the
forced contribution is

$$
-2S+2\beta j+\beta^2[b(k-j)+2(D-bj)]+o(1).
$$

In the cross-tag mean the two shifted linear terms cost
$-2m\beta^3 b\sum_v c_v/n=-4B+o(1)$ for $j\le10S$. The quadratic correction to
$1-e^{-\Gamma}$ costs $-(b+1)R_3$. The centered linear terms each have
variance $(mb\beta/n)^2 n\beta^2=B$, and the centered diagonal product has
variance $(mb/n)^2 n\beta^4=B$, up to $o(1)$ under the tilt. The third-order
error is bounded by $na^{O(1)}/\mu^3=o(1)$. The off-diagonal coefficient
$O(\mu a/n)$ times the squared range parameter or the squared mean
displacement on p. 14 is $o(1)$ in either case. Thus the local exponential
contribution $3B/2$ leaves $-5B/2$, and $\beta^2 bk=bR_3$ leaves $-R_3$, as in
(5.2). The diagonal spatial term is subtracted in the weight. Centered sums
over forced edges can be controlled by changing one $U_v$, since only $O(a)$
forced edges meet that vertex and the remaining incidences lose another factor
$O(a/n)$.

After fixing the witness vertices, the remaining permutation gives a
hypergeometric top intersection. At parameter $2\beta^2$ the variance error is
$O(n\beta^4)=o(1)$. This returns $2B$, with $O(\beta^2(h+z_w))$ in the log.
The identical top factor is obtained by expanding $(k)_j^2$ and $1/(n)_{bj}$
in (3.5). The remainder is $O(a^{O(1)}S^3/n^2)=o(1)$, and at $j=S$,

$$
2\beta S+\left(\frac{b^2}{2n}-\frac1k\right)S^2
=R_3+B/2 .
$$

The Lipschitz exponent on $j\le10S$ has square times $S$ of order
$S(a/\mu)^2=o(1)$, which controls the Poisson exponential average. Beyond
$10S$ the Poisson rate $10\log10-9>1$ beats the crude $e^{S+o(S)}$ allowance.
The cutoff interval $1-2u<\zeta<1/2$ is nonempty. These tests support the bulk
cancellation.

**Count restriction and return to $G_n$, pp. 14–16.** Adding $t/\sqrt m$ to
the tags gives a scalar $t^2/2$ and a discrepancy $t(L'_0-k_R)/\sqrt m$ from
forced classes. The deterministic $O(a^{O(1)}S)$ deviations are $o(\sqrt m)$,
since $u>1/3$. The one-sided transforms can identify a probability law by
tilting at an interior negative argument, applying continuity on an open
interval there and undoing the tilt on compact intervals, with tightness from
the resulting full limiting mass. For a pair **upper** estimate this requires
a genuine dominating measure, for instance retaining only the candidate events
used in that estimate and including the actual count in the transform. An
upper bound on transforms alone does not imply the asserted tail fraction.
Reading pp. 14–15 in that sense requires the omitted-candidate estimate in
that measure. The common count event is essential. A single fraction
$\rho=1-\Phi(z)$ and a pair upper fraction $\rho$ give success at least
$\rho-o(1)$ by Cauchy–Schwarz, sufficient inside an event of probability
$\rho+o(1)$.

For the count truncation $\Gamma_U+\Gamma_{U'}-\beta\ge\beta/2$ and the
displayed scalar identity is exact. The log cost relative to the single law is
$S/2+o(\sqrt S)$ for $W e^{\beta(X_b-m)}$. On $Y_b\ge z$ a violation of the
cutoff exceeds this scale by $\kappa\sqrt S$ in the log. For similar pairs the
stated one-weight bound and the cutoff together cost
$S/2-z\sqrt S+\kappa\sqrt S+o(\sqrt S)$, leaving the required positive gap
against $\log E$. The external lemma at this point applies to the unweighted
enumeration on one common domain, not to the conditional law directly.

For a seed-independent residue the product-law removed count has variance at
most its mean times $1+o(1)$ by the overlap estimate. This variance bound does
not follow automatically under no-$a$ conditioning. The needed $o_P(\sqrt m)$
control can be obtained using the joint planting comparison and the p. 16
change bound for the whole count, which also bounds the change in the removed
count by monotonicity. The crossing-avoidance likelihood on p. 15 also needs
control in relative terms. For a residue conditioned on no internal $a$-set,
the sum of conditional crossing probabilities has mean at most
$\delta=\mu_a(n)-\mu_a(x)$ by Harris. The sum of their squares has expectation
$o(1)$ since every crossing candidate has at least $a-1$ unexposed pairs and
$\delta q^{a-1}=o(1)$. The product lower bound for conditional avoidance and
the normalizer $e^{-\delta+o(1)}$ then suffice. More explicitly, if $Z$
denotes the negative log conditional avoidance probability, Harris gives
$\mathbb E Z\le\delta+o(1)$. Hence for the normalized likelihood $T$,
$\mathbb E[-\log T]\le o(1)$, implying $L^1$ convergence by Pinsker. This
justifies the required transfer without presuming a product variance
inequality in the conditioned law.

The maximum matching loss is $O_P(\mu^2a^2/n)=o_P(\sqrt\mu)$ with the fixed
upper margin to $2/3$. The log of the omission sum is
$O(a\mu^2/n)=o(\sqrt\mu L)$. In the product scalar Poisson approximation both
neighborhood sums divided by $m$ vanish. The inside-seed count $O(a\mu)$ and
the noncontainment sum $O(m\mu a^{O(1)}/n^2)+n^{o(1)}$ are $o(\sqrt m)$. Thus
the independence of the seed count from the background is the correct source
of the two independent limits. Finally $w_aw_b\asymp\sqrt n/(a^{5/2}L)$ and
$W_n^2\ge2w_aw_b$, giving $W_n\ge n^{1/4-o(1)}$. These scale checks do not
extend the two-count proof to the missing transition.

## Premises and reading depth

I found no native mathematical ledger claim used as an established premise.
There is no batch order or pending dependency. The supplied literature claim
is the target, and the two problem questions and quotation fix its scope. I
checked the following external interfaces against the supplied editions. PDF
page numbers for Heckel and Panagiotou (HP) exceed their printed body numbers
by two.

- **HP,** *Colouring random graphs: Tame colourings*, arXiv:2306.07253v3, 25
  September 2024, `premises/hp.pdf`. **Claims checked and proofs partially
  verified** as specified below. HP's $b=1/(1-p)=2$ differs from the
  manuscript's class size $b$. HP's fixed edge count is
  $\lfloor p\binom x2\rfloor$, distinct from the manuscript's expected number
  $m$ of $b$-sets. In the applications below the domain has order $x$ or, for
  a leftover complete profile, its own order $\tau x$.
  - PDF pp. 6, 8–10, 12–14, (1.6), Definitions 2.1 and 2.3, Lemma 2.2,
    Proposition 2.4 and Lemmas 3.1–3.7. I checked the statements, the
    elementary counting and the size estimates used here. For complete
    profiles the ordered count divides by $\prod k_i!$ for the unordered
    count, and for partial profiles the vertex numerator is $(x)_h$ for $h$
    occupied vertices. Fixed-edge properness costs $\binom{N_x-f}{\lfloor
    pN_x\rfloor}/\binom{N_x}{\lfloor pN_x\rfloor}\sim q^f e^{-pf^2/(2qN_x)}$
    when $f=o(x^{4/3})$, as here. The independent-set means have exponent
    $\alpha_0-u+O(\log\log x/\log x)$ for integer $u\le\alpha_0$ at bounded
    gap, with successive ratios supplying the adjacent cases.
  - For support in $[0.1\alpha,10\alpha]$ and
    $\sum \kappa_i(\alpha-i)^2=O(1)$, HP 3.3 gives either unordered log
    expectation divided by $x$ as
    $-(1-\kappa)\log(1-\kappa)+\sum\kappa_i(\alpha_0-1-A-i)/A+o(1)$. HP 3.4
    for a complete profile with that support and average above
    $\alpha_0-1-A+C$ gives at most $-C/A+o(1)$ for fixed $C>0$, without the
    gap condition. Gaussian tails supply the moment condition where used, and
    the residual size restrictions preserve the support. HP 3.5 gives the
    lower exponent $-(1-\kappa)\log(1-\kappa)-(1-\delta/A)\kappa$ with
    $O(\log^2 x)$ log error when the cap is $\alpha_0-O(1)$, its mean count at
    least $x^{1+\varepsilon}$, $0<\delta<\varepsilon$, and the minimum size is
    asymptotic to $2\log_2 x$. Under these hypotheses HP 3.6 gives a factor
    $\exp(\Theta(x/\log^3 x))$ above squared class choices in the product
    expectation for subprofile mass between $\log^{-3}x$ and a small
    $C(\varepsilon)$. For the stronger $\Omega(h)$ log loss on p. 8, use 3.5
    and $\log\prod\binom{k_i}{\ell_i}=O((h/a)\log(ex/h))=o(h)$ in this range.
    I did not reconstruct HP's appendix proofs.
  - PDF pp. 39–43 and 48–54, (7.1)–(7.15), Lemmas 7.1–7.8 and 7.17–7.20. I
    checked the constrained optimizer, the centered ratio and the rounding
    argument, and read the compact subprofile proof through (7.33) and its
    derivation. With integer cap $t=\alpha_0-O(1)$, mean
    $2\le x/j=t-\Theta(1)$, the optimizing law is proportional to
    $e^{iy}/d_i$, $y=2\log x-\log\log x+O(1)$, and
    $\partial_jL_0=A\log^2 x+O(\log x\log\log x)$. The gap probabilities
    satisfy $\xi_{i+1}\le C2^{-i}\xi_i$. The rounding has count error
    $O(\sqrt{\log x})$ in sum, support above $\alpha-O(\sqrt{\log x})$, and
    log expectation $L_0+O(\log^{3/2}x)$. For $t=\alpha-1,\alpha-2$, the first
    threshold $k_t=\min\{j:E_{x,j,t}\ge1\}$ has $x/k_t=\alpha_0-1-A+o(1)$. The
    limiting gap law there has weights proportional to $e^{\mu i}2^{-i^2/2}$.
    For $j=k_t+o(x/\log^2 x)$ and $\mu_t(x)\ge x^{1.05}$, 7.20(d) gives for
    its rounded profile and every fixed $\delta>0$ a factor $e^{C_\delta x}$
    above squared class choices for product expectations of subprofiles with
    mass in $[\delta,1-\delta]$. This applies at the endpoints since
    $x/n\to1$, $\alpha_0(x)-c=2+o(1)$, and the change of mean from the
    reference is $o(1)$, and in the upper cases with cap $b$ at fixed interior
    phase. The fixed lower residues with a nonvanishing removed fraction
    require the separate p. 8 calculation. I did not verify HP's numerical
    auxiliaries in §7.4 or the appendices. The appeal on HP PDF p. 53 to Lemma
    3.9 needs monotonicity for the stated compactness inference in general.
    The partial sums there are increasing, and the uniform Gaussian tail also
    gives the needed convergence directly.
  - PDF pp. 15–24 and 36–39, Definitions 4.1–4.2 and 6.1, Propositions
    4.3–4.4, Lemmas 5.1–5.3, Fact 6.2, (6.2), Lemmas 6.3–6.5 and
    (6.28)–(6.31). I read the witness proofs and checked the similar-pair
    enumeration. Tameness requires a complete bounded profile,
    $\kappa_i<2^{-(\alpha-i)\gamma(\alpha-i)}$ for increasing
    $\gamma\to\infty$, and the fixed-edge log expectation bounded below as in
    Definition 2.3(b) for some $c_*>0$. The rounded positive-threshold
    profiles of §5 have the tail and positive log margin. Relevance requires
    in each direction $z\le2$ or $z\ge u-2(\alpha-u)-1$, a $1,u-1$ split for
    $z=2$, and at most $\log^3 x$ such parts covering all but at most one
    vertex of a part on the other side. HP's witnesses give probability
    $1-o(1)$ conditional on a single proper partition in the stated unweighted
    laws. Their estimates count $O(a^2)$ prescribed pairs per witness, stable
    under an $O(a/n)$ edge tilt. They do not automatically cover forced $H$,
    nor is singleton completion a tame profile. The two-large-part restriction
    uses the argument counting almost fully covered **large** parts in both
    directions. A literal application of HP's single-partition event $D_\pi$
    to a singleton would count it as almost fully covered whenever met. The
    fixed-edge similar-pair estimate is $x^{O(1)}/\mathbb E_m\bar X$ after
    division by $(\mathbb E_m Z)^2$, for identical fraction above
    $1-x^{-c_*/3}$. The underlying (6.28) bounds $\sum q^{f-g}$ by
    $P\prod k_i!\,x^{O(1)}$ on one domain, where $P$ counts ordered
    partitions. This is the usable combinatorial bound on p. 15. Its proof
    pays a factor $q^{u-1}$ for each exceptional vertex and an exponentially
    small factor in $\log^2 x$ per scrambled row. I did not treat the full
    fixed-edge second moment as a theorem about different residues, tags or
    exact labels.
- **Arratia, Goldstein and Gordon**, *Two moments suffice for Poisson
  approximations*, 1989, `premises/agg.pdf`, §2, Theorem 1, PDF pp. 2–3,
  printed pp. 10–11. **Claims checked**, including the factor two in their
  norm. With positive Bernoulli means of finite positive sum $\lambda$,
  neighborhoods containing the index and joint independence outside, the
  supremum event error is bounded by $(1-e^{-\lambda})(b_1+b_2)/\lambda$, with
  the sum of products over neighborhoods and joint successes over distinct
  neighbors. In the product graph, sharing a pair defines these neighborhoods.
  Dividing the sums by $m$ gives $O(ma^4/n^2)+n^{-1+o(1)}$ for the scalar
  count on p. 16. This theorem supplies no variation bound for a graph jointly
  with its planted labels.
- **Hoeffding**, *Probability inequalities for sums of bounded random
  variables*, 1963, `premises/hoeffding.pdf`, PDF pp. 2, 5, printed pp. 13,
  16, Theorem 2 (2.6). **Claim checked** from the printed pages. For
  independent variables in intervals of lengths $c_i$, the upper deviation
  $s>0$ of their sum costs at most $e^{-2s^2/\sum c_i^2}$ for positive
  denominator. Apply also to negatives. The indexed labels are independent
  before the coupling edits, and their hole counts in each fixed residue are
  bounded by $Q$.
- **Other probability facts.** I checked the elementary arguments in the
  supplied text for Harris on product Bernoulli coordinates, the
  independent-coordinate variance and bounded-difference inequalities, the
  finite-vector Pinsker inequality and Paley–Zygmund for a nonnegative
  variable of finite positive second moment. I used the stated standard
  background of Stirling, Markov, the diverging-mean Poisson normal limit and
  continuity of moment generating functions near zero. None asserts
  conditional independence of the exact labels.
- **Historical scope.** I read `premises/heckel.png`, the supplied excerpt of
  Heckel, arXiv:1906.11808v2, p. 2. It asks about intervals of constant
  length. I did not infer the arbitrary-set version or the second question
  from that excerpt. Those come from the frozen problem. The full historical
  works [1], [2], [4] were outside the supplied reading. Their accounts of
  earlier results are not premises of this review. The cap location attributed
  jointly to [4, 3] is available in HP Lemma 7.4.

## Checklist verdicts

- **Quantifiers and scope — argument fails to cover every order.** The phase
  subdivision itself covers both endpoints, interior compact intervals and
  $1/3$. There is no silent density-to-all upgrade, but the actual transition
  comparison fails. The endpoints require $b=a-1$ at phase zero and $b=a$ at
  phase one.
- **Circularity — no circular use found.** The proposed centering comes from
  first moments and matching sums. No induction presupposes termination.
- **Models and conventions — failed at p. 9.** The conditional law is the
  product law with all label pairs absent *and* avoidance of every other
  label. The omitted stars remain excluded. The exchange between the simpler
  product weight and this law fails in relative units. Classification of an
  axiom-system extension and its entailment are inapplicable. The
  model-transfer issue for random graphs is addressed directly above.
- **Finite and statistical overreach — no finite or empirical generalization,
  but an unsupported probabilistic estimate.** No simulations or correlated
  samples are used as evidence. The single mean fails even with the actual
  correlations included as in (A).
- **Uniformity and carried hypotheses — failed.** Constants in compact phase
  estimates may depend on both fixed ends of the interval, and in the final
  assertion on fixed $d$. They do not allow passage through a vanishing margin
  at $1/3$. The star upper bound is uniform on the retained partitions, so
  discarding atypical ones cannot justify the printed equality. I found no
  extrapolation from finitely many family members. An omitted phase is an
  exceptional sequence of graph orders even if other estimates hold with high
  probability along their own sequences.
- **Extremal conclusions — valid conditionally.** For variables tending in law
  to a continuous distribution, monotonicity and a finite grid with small tail
  mass give uniform convergence of the distribution functions. The mass of a
  closed interval is the difference of a right value and a left limit,
  uniformly small at shrinking length. This controls the supremum in
  probability over real centers directly. No sharpness or attainment is
  needed.
- **Consequences and composition — implications valid, unconditional proof
  fails.** On the asserted approximation scales the comparison errors can be
  absorbed in the intervals, since $\gamma<\sigma$ on each fixed lower
  interval, $1/4<1/3$ at the transition and $d<1/4$ in the two-count limit.
  But the comparison supplying the transition error is missing. If the theorem
  held, any deterministic set of at most $C$ integers would have mass at most
  $C L_n(0)\le C L_n(n^d)\to0$, including arbitrarily separated values. For
  every allowed $\omega$, the open interval at **each** center has mass at
  most $L_n(n^d)$, eventually strictly below $1/2$. Both deductions on p. 16
  and in Covers survive as implications. Neither supplies its own proof of the
  hypothesis.
- **Computation — inapplicable.** There is no computational proof, certified
  numerical bracket, iteration limit, test harness, failing input requirement
  or cache-dependent gate. The constants checked here come from inequalities.
- **Reproduction — inapplicable to computation.** There are no rerun or
  executable coverage claims. The critical derivation (A)–(B) is supplied
  analytically.
- **Source and verdict fidelity — checked within scope.** The claim and
  consequences match the supplied Theorem 1.1 and §6. No source premise
  asserts the missing exact-label estimate. Prior verifier quotations and
  standing were excluded and thus inapplicable. The verdict is written in
  full.

## Verdict and limitations

**proof defective; statement unresolved** for the supplied argument for the
all-orders theorem. The precise failed clause is the conditional single
weighted mean on p. 9 and hence the relative normalization leading to the
transition comparison on p. 10. A correction could conceivably cancel the star
costs between two moments, but that cancellation and its required error bounds
have not been established here. This review does not disprove
anti-concentration, decide either original question by another route, or
certify every other compressed estimate in isolation. It assigns no grade or
tier.
