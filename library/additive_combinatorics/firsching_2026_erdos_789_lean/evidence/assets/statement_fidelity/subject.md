# Mathematical subject for Problem 789

Frozen 2026-12-22T04:26:24Z.
The review contract was `docs/verification.md` on that date.

The source card path is `library/additive_combinatorics/firsching_2026_erdos_789_lean`.
Its `evidence/assets/erdos_789_formalization.tar.gz` contains the selected
files of `mo271/formal-conjectures` at
`57a0dc60e2cc245b69870647d122fb851f72d8e4`.
The project root has `lean-toolchain` (`leanprover/lean4:v4.33.1`),
`lakefile.toml` and `lake-manifest.json`.
The comparison files are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` on the card.
The modules are `Challenge` and `Solution`.
The solution module imports `FormalConjectures.ErdosProblems.«789»`.

- `Erdos789.erdos_789.variants.sqrt_loglog_div_log_isBigO` from `FormalConjectures/ErdosProblems/789.lean` lines 907–909

Source `wiki/problems/additive_combinatorics/E0789/_index.md` lines 24–47

**Statement.** Let $h(n)$ be maximal such that if $A\subseteq \mathbb{Z}$ with
$\lvert A\rvert=n$ then there is $B\subseteq A$ with $\lvert B\rvert \geq h(n)$
such that if $a_1+\cdots+a_r=b_1+\cdots+b_s$ with $a_i,b_i\in B$ then $r=s$.

Estimate $h(n)$.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (the page
showed no last-edited date). The condition on $B$ is Straus's admissibility: two
sums of distinct elements of $B$ with different numbers of summands never
coincide (Erdős 1962, condition (1'); Erdős, Nicolas and Sárközy 1991, p. 55;
Deshouillers and Freiman 1999, p. 141), which erdosproblems.com's Problem 874
states for subsets of $\{1,\ldots,N\}$ and Problem 875 for infinite sets. Two
conventions are implicit. The summands are distinct elements of $B$ (the
sources' sums run over subsets, and the formal-conjectures statement takes
subsets $T,S\subseteq B$); a reading with repeated summands would forbid more
(for instance $x$ and $2x$ together) and is not the sources'. The empty subset
is excluded by the formal-conjectures statement (both subsets nonempty); for
sets of positive integers this changes nothing, but erdosproblems.com allows
$A\subseteq\mathbb Z$, where an empty sum $0$ could coincide with a nonempty
one. Erdős states the problem for $n$ real numbers (1965, p. 188, with the
notational slip of defining $k(n)$ and writing $h(n)$ in the display) and for
$n$ integers (1973, p. 130); the lower-bound constructions work for arbitrary
reals and the upper-bound witness is $\{1,\ldots,n\}$, so the sources do not
separate the integer and positive-integer cases.

Source `wiki/problems/additive_combinatorics/E0789/claims/2026_09_12_korsky.md` lines 32–44

**Claim.** Every set $A$ of $n$ integers contains an admissible subset $B$,
one in which two sums of distinct elements with different numbers of
summands never coincide, with

$$
|B|\gg\sqrt{\frac{n\log\log n}{\log n}},
$$

so that $h(n)\gg(n\log\log n/\log n)^{1/2}$ in the notation of
[[problems/additive_combinatorics/E0789/_index|Problem 789]]. With Straus's
upper bound $h(n)\ll n^{1/2}$ this would confine $h(n)$ to the range between
$n^{1/2}(\log\log n/\log n)^{1/2}$ and a constant times $n^{1/2}$, a window
of relative width $(\log n/\log\log n)^{1/2}$

Source `wiki/problems/additive_combinatorics/E0789/claims/1966_01_01_straus.md` lines 29–33

**Claim.** E. G. Straus, *On a problem in combinatorial number theory*, J.
Math. Sci. 1 (1966), 77--80, cited as [St66] on the problem page: an
admissible subset of $\{1,\ldots,N\}$, one in which two sums of distinct
elements with different numbers of summands never coincide, has at most
$(4/\sqrt3+o(1))\sqrt N$ elements.

# Proposed result page at library/additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789.md

---
name: additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789
title: Korsky's lower bound for admissible subsets
desc: |
  For all sufficiently large $n$, each set of $n$ integers has an admissible
  subset of size at least a positive constant times $\sqrt{n\log\log n/\log n}$.
created: 2026-12-22T04:37:10Z
updated: 2026-12-22T04:37:10Z
---

***

**Statement.** Call a finite set $B\subseteq\mathbb Z$ admissible if for
every pair of nonempty subsets $T,S\subseteq B$,

$$
\sum_{a\in T}a=\sum_{b\in S}b\quad\Longrightarrow\quad |T|=|S|.
$$

The sets may overlap. Each element occurs at most once in each sum.
For $n\in\mathbb N$, let $h(n)$ be the greatest nonnegative integer $m$
such that every set $A$ of $n$ integers contains an admissible subset
$B\subseteq A$ of size at least $m$. There is a real constant $c>0$
such that for all sufficiently large $n$,

$$
h(n)\ge c\sqrt{\frac{n\log\log n}{\log n}}.
$$

**Source.** The [[additive_combinatorics/firsching_2026_erdos_789_lean/_index|Firsching development]],
`FormalConjectures/ErdosProblems/789.lean`, lines 56–58 and 62–63,
defines `Erdos789.IsSubsetSumSeparatingCard` and
`Erdos789.subsetSumThreshold`. The latter takes the supremum in the natural
numbers of the guaranteed sizes. This set contains zero and is bounded by
$n$. Lines 907–909 state
`Erdos789.erdos_789.variants.sqrt_loglog_div_log_isBigO`, with the
square root on the left of the big-O relation. The logarithms are natural.

**Bears on.** This is the lower bound in
[[../wiki/problems/additive_combinatorics/E0789/claims/2026_09_12_korsky|Korsky's claim]]
for [[../wiki/problems/additive_combinatorics/E0789/_index|Problem 789]].
Straus's upper bound is a separate result. The order of growth remains
undetermined by these two bounds.
