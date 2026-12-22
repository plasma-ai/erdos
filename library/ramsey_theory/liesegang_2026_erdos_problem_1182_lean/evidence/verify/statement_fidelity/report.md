---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/report
title: "Problem 1182 — statement fidelity of the Ramsey thresholds"
desc: |
  Review for Problem 1182. The three parts concern orders of magnitude and
  divergence. The comparisons account for the cap on the number of edges.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 1182 — statement fidelity of the Ramsey thresholds

***

## Subject and independence

I reviewed the statements as an independent mathematical reviewer (GPT-6)
in a fresh context. I had no role in constructing the statements or proofs
and had received no earlier assessment. The freeze was 2026-12-22 02:23 UTC.
I examined the supplied text on 2026-12-22 at 02:24–02:25 UTC.

The subject is registry entry `PALOMAR-2026-11-28-000021-v1`, archive
member `Challenge.lean`, particularly `SimpleGraph.graphRamsey` at lines
62–64, `Erdos1182.IsTriangleGood`, `f` and `F` at lines 74–95, the two
answer functions and all eight theorem types at lines 97–172. The reference
is the supplied Problem 1182 extract, “Registered targets”, “Statement”,
“Formulation”, “Claim” and the separate statements of Parts i–iii. I
tested whether the types cover the stated orders of magnitude and the
question about divergence.

The allowed and examined texts were the frozen `subject.md`, `Challenge.lean`
and `verification.md` for Problems 1182 and 1139. The latter problem supplies
no premise here. A preliminary line count used a wider file pattern with
its output restricted to those two problems. No other subject text or
counts reached me. I saw no other assessments, private mathematical
discussion, proof files or external sources. I used the supplied text
unchanged. All checks below are mathematical. I did not inspect imported
source, compile declarations or check proof terms.

## Restatement

For a simple graph $G$ on $n$ vertices write $R(G)$ for the least natural
$N$ such that **every** red-blue coloring of the pairs of $N$ vertices has
a red triangle or a blue subgraph isomorphic to $G$. Extra blue edges are
allowed. Call $G$ good when $R(G)=2n-1$. For positive $n$,

- $f(n)$ is the largest edge count attained by **some** connected good
  graph of order $n$.
- $F(n)$ is the largest integer $0\le q\le\binom n2$ such that **every**
  connected graph of order $n$ with **at most** $q$ edges is good.

Write $g(n)=n^{3/2}\sqrt{\log n}$ and
$h(n)=n^{5/3}(\log n)^{2/3}$. All names in the table have prefix
`Erdos1182.erdos_1182.` The parts have separate reference statements in
the extract. The variants are compared with their local descriptions
and with the portions of the main question they address.

| Target and lines | Reading and fidelity |
| --- | --- |
| `parts.i` 99–111 | There are positive real $a,b$ and natural $N$ such that $a g(n)\le f(n)\le b g(n)$ for every $n\ge N$. Both sides of Part i are present. |
| `parts.ii` 115–123 | There are positive real $a,b$ and natural $N$ such that $an\le F(n)\le bn$ for every $n\ge N$. This is Part ii with independently chosen constants. |
| `parts.iii` 130–131 | For some real $M$, every natural $N$ admits $n\ge N$ with $F(n)/n<M$. This negates convergence to positive infinity exactly as in Part iii. |
| `variants.ramsey_ge` 138–139 | For every natural $n$ and every connected simple $G$ of order $n$, $2n-1\le R(G)$. This matches the lower bound in the Formulation. |
| `variants.chvatal` 145–146 | For every natural $n$ and every tree $T$ on $n$ vertices, $R(T)=2n-1$. The tree hypothesis includes connectedness. |
| `variants.F_ge_pred` 153 | For every natural $n\ge2$, $F(n)\ge n-1$. The smaller indices are outside this type. It gives the lower side of Part ii since $n-1\ge n/2$ in range. |
| `variants.f_lower` 160–162 | Some fixed real $A>0$ gives $Ag(n)<f(n)$ for all sufficiently large natural $n$. This supplies the lower side of Part i. |
| `variants.f_upper` 169–171 | Some fixed real $B>0$ gives $f(n)<Bh(n)$ for all sufficiently large natural $n$. This agrees with its local bound. It is too weak to give the upper side of Part i. |

In particular the main upper bound is independently present in
`parts.i`. The variant's comparison function is larger by
$h(n)/g(n)=(n\log n)^{1/6}\to\infty$. Reducing a positive lower
constant or increasing a positive upper constant on the tail absorbs the
strict versus weak inequalities. It cannot absorb this growing factor.

## Weakest steps

### 1. The coloring and the minimum

Choosing a graph $C$ on `Fin N` assigns exactly the red unordered pairs.
Its simple-graph complement gives exactly the blue pairs, with no loops.
The top graph on `Fin 3` is the triangle. Under the ordinary meaning of
`IsContained`, the witness is an injective edge-preserving map. It need
not reflect edges. For example, an all-blue triangle contains a blue
three-vertex path, which an induced-copy reading would reject. Relabeling
by a bijection with `Fin n` preserves all injections, connectivity and
edge counts. The cardinality of `edgeSet` counts each unordered edge once.

I checked that the natural infimum cannot return an empty-set default.
For $n\ge1$ put $r_1=1$ and $r_n=r_{n-1}+n$ for $n\ge2$. On $r_n$
vertices, if a vertex has at least $n$ red neighbors, either two of them
form a red edge, giving a red triangle, or they contain a blue $K_n$.
Otherwise a chosen vertex has at least $r_{n-1}$ blue neighbors. Induction
there gives a red triangle or a blue $K_{n-1}$ which the vertex extends.
Thus a finite bound exists for every $G$ of order $n$. At $n=0$ the
empty graph embeds already on zero vertices. The forcing property persists
on larger vertex sets by restriction, so the infimum is the first forcing
size.

For $n\ge1$, color across two sets of size $n-1$ red and within each
set blue. There is no red triangle or connected blue graph on $n$
vertices. This gives the lower bound $2n-1$ including the singleton case.
Natural subtraction causes no loss for a connected graph because it has a
vertex.

### 2. The two maxima

For $n\ge1$ the star with $n-1$ leaves witnesses nonemptiness for $f$.
In a coloring on $2n-1$ vertices without a red triangle, a vertex with
at least $n$ red neighbors gives a blue $K_n$ among them. Otherwise
every vertex has at least $n-1$ blue neighbors and gives the star. The
lower bound above gives equality. Every candidate edge count is at most
$\binom n2$, so the natural supremum is attained. This argument needs no
assumption that the separate theorem for all trees has been proved.

For $F$, zero qualifies because there is no connected edgeless graph for
$n\ge2$ and the singleton is good. The predicate is downward closed, and
the explicit cap makes the supremum a maximum. The universal hypothesis
uses a weak inequality, so the first bad edge count is already excluded.
For $n\ge2$ a connected graph with at most $n-1$ edges contains a
spanning tree of $n-1$ edges and therefore equals that tree. Together
with the stated tree implication and $n-1\le\binom n2$, this explains the
scope of `variants.F_ge_pred`.

### 3. The rates and the consequence

The answer functions take real powers with real exponents. In particular
$3/2$ does not truncate to one. The logarithm is real and the square root
in Part i applies only to the logarithm. At the natural-number upper
filter, $=\Theta$ means a big-O bound in each direction on eventual
norms. Both sides are nonnegative and the comparison functions are
positive for $n\ge2$. Taking a common tail and enlarging the two bounds
to positive constants gives the stated upper constant and the reciprocal
lower constant. Conversely those bounds give both big-O relations.

The division in Part iii is real. The natural input filter ranges over
all sufficiently large $n$ and the output filter tests each real lower
threshold. The value assigned to division by zero at $n=0$ is immaterial.
Part ii gives $F(n)/n\le b$ eventually, contradicting the eventual lower
threshold $b+1$. Part iii alone says only that one threshold fails
arbitrarily late. It asserts neither convergence to a finite value nor
a uniform bound on the full sequence.

## Strongest attack

I tried to make the cap on $F$ change the question. The opening Statement
does not specify a cap, while Part ii does. If all connected graphs of
order $n$ are good, every sufficiently large integer threshold works in
the uncapped version, so no largest one exists. This really happens at
$n=1,2$. The capped values are $F(1)=0$ and $F(2)=1$. At $n=0$ there is
no connected graph, and the natural empty supremum for $f$ and the capped
threshold for $F$ both give zero by convention.

For **every** $n\ge3$, color precisely the edges of a cycle of length
$2n-1$ red. It is triangle-free. An independent set on the cycle has at
most $n-1$ vertices because each selected vertex requires a distinct
unselected successor. Hence there is no blue $K_n$. The connected
$K_n$ is bad, so even the uncapped threshold is strictly below
$\binom n2$. In fact both thresholds equal one less than the smallest
bad edge count. The discrepancy at the initial indices cannot change any
of the three requested asymptotic statements. For a boundary check at
$n=3$, the path is good by the star argument and the triangle is bad by
the five-cycle, giving $f(3)=F(3)=2$.

## Checklist verdicts

| Check | Finding for the statements |
| --- | --- |
| Quantifiers and scope | Matched. The two extremal quantifiers differ as required, all eventual bounds use full tails, and the negative limit has the correct negation order. No density exceptions arise. |
| Circularity and induction | No target is assumed in identifying the extrema. The finite Ramsey bound decreases the clique size to one. The deduction from the tree variant is explicitly conditional on that variant. |
| Model and convention changes | Finite labels, unordered edges, non-induced copies and complementary colors preserve the problem. The cap is redundant on the entire tail by the cycle construction. |
| Finite and statistical overreach | No averaging, probabilistic heuristic or extrapolation from small cases. The constructions apply at each indicated order. |
| Uniformity | The positive constants precede the eventual quantifier. Their values need not coincide between the bounds or parts. |
| Extremal conclusions | The minimum and both maxima are genuine in the relevant range. The two small uncapped thresholds fail to exist as explained above. Growth is compared in edges, and the ratio uses real division. |
| Consequences and composition | The upper half of Part ii implies Part iii. The weaker upper variant alone would leave a gap, filled by the actual type of Part i. |
| Computation | No executable evidence, numerical brackets, statistical samples or iteration caps enter the comparison. All bounds and boundary cases above are exact. |
| Reproduction | No rerun, cached evidence, testing harness or proof replay is invoked. The constructions and inequalities are given directly. |
| Source and verdict fidelity | All eight types are accounted for. The three parts match the supplied separate statements. No prior verdict, historical priority or literature attribution is used as a premise. |

## Premises and verdict

I use the ordinary imported meanings of finite simple graphs, containment,
connectivity, trees, natural extrema, real functions and filter asymptotics.
The direct arguments above justify the extremal conventions without
consuming any local claim, external graph theorem, computational result or
sibling review. No dependency standing or acceptance order is required.
I compared the five variants with their descriptions in this module. No
separate external statements for those variants were supplied.

**Refutation-failed.** The three main targets give full coverage of the
Claim and of the problem read as asking for orders of magnitude and the
answer to the divergence question. The five variants agree with their
stated narrower scopes. The small-order convention for $F$ matters only
if one asks for the literal uncapped maximum at every index. This is a
statement review only and establishes no proof, leading constant or exact
asymptotic equivalent.
